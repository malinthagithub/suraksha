import unittest,threading,urllib.request,urllib.error,json,os
from unittest.mock import patch
from http.server import ThreadingHTTPServer
from server import analyze,Handler
class Test(unittest.TestCase):
 def test_high(self): self.assertEqual(analyze('Urgent send OTP')['risk'],'high')
 def test_unknown(self): self.assertEqual(analyze('Meeting tomorrow')['risk'],'unknown')
 def test_url(self): self.assertEqual(analyze('http://bit.ly/test')['risk'],'caution')
 def test_sinhala(self): self.assertEqual(analyze('වහාම මුදල් ගෙවන්න')['risk'],'high')
 def test_invalid_url(self): self.assertIn('reasons',analyze('https://[bad'))
 def test_http(self):
  s=ThreadingHTTPServer(('127.0.0.1',0),Handler); t=threading.Thread(target=s.serve_forever,daemon=True);t.start(); base='http://127.0.0.1:'+str(s.server_port)
  try:
   self.assertEqual(urllib.request.urlopen(base+'/').status,200)
   self.assertTrue(json.load(urllib.request.urlopen(base+'/health'))['ok'])
   def post(data): return urllib.request.urlopen(urllib.request.Request(base+'/api/scan',data=json.dumps(data).encode(),headers={'Content-Type':'application/json'}))
   self.assertEqual(json.load(post({'message':'urgent OTP'}))['risk'],'high')
   with patch.dict(os.environ,{'GEMINI_API_KEY':'fake'}),patch('server.ai_review',return_value='test'):
    self.assertEqual(json.load(post({'message':'urgent OTP','ai':True,'sample':'bank'}))['mode'],'rules+ai')
   with self.assertRaises(urllib.error.HTTPError) as e: post({'message':''})
   self.assertEqual(e.exception.code,400)
  finally: s.shutdown();s.server_close()
if __name__=='__main__': unittest.main()
