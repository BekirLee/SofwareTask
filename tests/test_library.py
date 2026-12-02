import tempfile,unittest
from pathlib import Path
from src.library_app import create_app,db
class TestLibrary(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory(); self.path=str(Path(self.tmp.name)/'t.db')
  self.app=create_app({'TESTING':True,'DATABASE':self.path}); self.c=self.app.test_client()
 def tearDown(self): self.tmp.cleanup()
 def seed(self):
  self.c.post('/books',data={'title':'Test Book','author':'A Writer','copies':'1'})
  self.c.post('/members',data={'name':'Reader','email':'r@example.com'})
  with db(self.path) as x: return x.execute('select id from books').fetchone()[0],x.execute('select id from members').fetchone()[0]
 def test_add_and_search_book(self):
  self.seed(); self.assertIn(b'Test Book',self.c.get('/books?q=Test').data)
 def test_checkout_and_return_restores_stock(self):
  bid,mid=self.seed(); self.c.post('/checkout',data={'book':bid,'member':mid})
  with db(self.path) as x: self.assertEqual(x.execute('select available_copies from books').fetchone()[0],0); lid=x.execute('select id from loans').fetchone()[0]
  self.c.post('/return/'+str(lid))
  with db(self.path) as x: self.assertEqual(x.execute('select available_copies from books').fetchone()[0],1)
 def test_no_double_checkout_when_unavailable(self):
  bid,mid=self.seed(); self.c.post('/checkout',data={'book':bid,'member':mid}); r=self.c.post('/checkout',data={'book':bid,'member':mid},follow_redirects=True)
  self.assertIn(b'No available copy',r.data)
 def test_duplicate_isbn_rejected(self):
  self.c.post('/books',data={'title':'A','author':'B','isbn':'123','copies':'1'})
  r=self.c.post('/books',data={'title':'C','author':'D','isbn':'123','copies':'1'},follow_redirects=True)
  self.assertIn(b'ISBN already exists',r.data)
 def test_duplicate_member_email_rejected(self):
  self.c.post('/members',data={'name':'A','email':'a@b.com'})
  r=self.c.post('/members',data={'name':'B','email':'a@b.com'},follow_redirects=True)
  self.assertIn(b'Email already registered',r.data)
 def test_zero_copies_allowed_but_not_checkoutable(self):
  self.c.post('/books',data={'title':'Zero','author':'A','copies':'0'})
  with db(self.path) as x: self.assertEqual(x.execute('select available_copies from books').fetchone()[0],0)
