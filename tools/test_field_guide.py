"""Artifact facts are compared to canonical data and extracted PDF text."""
from pathlib import Path
import json,tempfile,shutil,unittest
from check_field_guide import check,ROOT
class FieldGuide(unittest.TestCase):
 def test_current_pdf(self):self.assertTrue(check())
 def test_stale_version_sources_generator_and_pdf_rejected(self):
  # Only replace the manifest or PDF through a temporary root; canonical inputs
  # remain linked to the checked source so changing a copied manifest is insufficient.
  for mutation in ('build','sources','generator_sha256','pdf_sha256'):
   with self.subTest(mutation=mutation),tempfile.TemporaryDirectory() as tmp:
    r=Path(tmp)
    for name in ('tools','evidence','index.html','field-guide.pdf'): (r/name).symlink_to(ROOT/name)
    m=json.loads((ROOT/'field-guide-manifest.json').read_text())
    m[mutation]='stale' if mutation!='sources' else {}
    (r/'field-guide-manifest.json').write_text(json.dumps(m))
    with self.assertRaises(AssertionError):check(r)
 def test_return_button_annotation_is_required(self):
  from pypdf import PdfReader,PdfWriter
  from hashlib import sha256
  with tempfile.TemporaryDirectory() as tmp:
   r=Path(tmp)
   for name in ('tools','evidence','index.html'):(r/name).symlink_to(ROOT/name)
   reader=PdfReader(ROOT/'field-guide.pdf');writer=PdfWriter()
   for page in reader.pages:writer.add_page(page)
   writer.add_metadata(dict(reader.metadata))
   del writer.pages[1]['/Annots']
   writer.write(r/'field-guide.pdf')
   m=json.loads((ROOT/'field-guide-manifest.json').read_text())
   m['pdf_sha256']=sha256((r/'field-guide.pdf').read_bytes()).hexdigest()
   (r/'field-guide-manifest.json').write_text(json.dumps(m))
   with self.assertRaisesRegex(AssertionError,'Missing PDF return link'):check(r)
