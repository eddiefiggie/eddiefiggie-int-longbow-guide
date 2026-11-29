from datetime import datetime, timezone
from pathlib import Path
import copy, json, unittest
from unittest.mock import patch
from check_pages_release import content, validate_deployment, check, ROOT

class PagesRelease(unittest.TestCase):
    def test_pacific_rollover_after_pr_validation(self):
        h=lambda b:'<span class="build-date">build '+b+'</span>'
        old=h('11-29-26.9');new=h('11-29-26.10');m={'build':'11-29-26.10','files':{}}
        self.assertTrue(validate_deployment(old,new,m,None,datetime(2026,11,30,7,59,tzinfo=timezone.utc)))
        with self.assertRaises(AssertionError):
            validate_deployment(old,new,m,None,datetime(2026,11,30,8,0,tzinfo=timezone.utc))
        m['build']='11-30-26.1'
        self.assertTrue(validate_deployment(old,h(m['build']),m,None,datetime(2026,11,30,8,tzinfo=timezone.utc)))

    def test_same_build_admin_rerun_requires_identical_reader_content(self):
        html='<span class="build-date">build 11-29-26.10</span>'
        m={'build':'11-29-26.10','files':{'index.html':'a','field-guide.pdf':'b'}}
        now=datetime(2026,12,2,tzinfo=timezone.utc)
        self.assertTrue(validate_deployment(html,html,m,copy.deepcopy(m),now))
        for previous in (None,{}, {'build':m['build'],'files':{'index.html':'a'}}):
            with self.subTest(previous=previous),self.assertRaises(AssertionError):
                validate_deployment(html,html,m,previous,now)
        changed=copy.deepcopy(m);changed['files']['field-guide.pdf']='different'
        with self.assertRaises(AssertionError):validate_deployment(html,html,changed,m,now)
        with self.assertRaises(AssertionError):validate_deployment(html,html+' changed',m,m,now)
        with self.assertRaises(ValueError):validate_deployment('missing stamp',html,m,None,now)

    def test_current_inventory_and_fail_closed_published_access(self):
        m=content();self.assertEqual(m,json.loads((ROOT/'release-content.json').read_text()))
        self.assertIn('field-guide.pdf',m['files']);self.assertIn('field-guide-manifest.json',m['files'])
        self.assertTrue(any(p.startswith('img/') for p in m['files']))
        def unavailable(url):raise OSError('unavailable')
        with self.assertRaises(OSError):check(read=unavailable)
        published=(ROOT/'index.html').read_text()
        def read(url):return published if url.endswith('index.html') else json.dumps(m)
        check(read=read,now=datetime(2027,1,1,tzinfo=timezone.utc))

    def test_stale_or_missing_recorded_content_blocks_before_network(self):
        actual=content()
        for kind in ('changed PDF','missing PDF','new page'):
            altered=copy.deepcopy(actual)
            if kind=='changed PDF':altered['files']['field-guide.pdf']='changed'
            elif kind=='missing PDF':del altered['files']['field-guide.pdf']
            else:altered['files']['new.html']='new'
            with self.subTest(kind=kind),patch('check_pages_release.content',return_value=altered):
                with self.assertRaisesRegex(AssertionError,'Stale or incomplete'):
                    check(read=lambda url:self.fail('must reject stale inventory before network'))

    def test_workflow_gates_both_before_upload_and_before_deploy(self):
        s=(ROOT/'.github/workflows/pages.yml').read_text()
        def validate(s):
            install=s.index('pip install -r tools/requirements-field-guide.txt')
            upload=s.index('uses: actions/upload-pages-artifact@v3')
            deploy=s.index('uses: actions/deploy-pages@v4')
            gates=[i for i in range(len(s)) if s.startswith('python3 tools/check_pages_release.py',i)]
            pdf=[i for i in range(len(s)) if s.startswith('python3 tools/check_field_guide.py',i)]
            assert len(gates)==len(pdf)==2
            assert install<pdf[0]<gates[0]<upload<pdf[1]<gates[1]<deploy
            assert 'continue-on-error' not in s
        validate(s)
        for command in ('python3 tools/check_pages_release.py','python3 tools/check_field_guide.py'):
            with self.assertRaises(AssertionError):validate(s.replace(command,'true',1))
