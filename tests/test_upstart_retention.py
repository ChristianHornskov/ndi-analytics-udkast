"""Exercise the actual pilot renderer with controlled feeds, without publishing test data."""
import copy, json, os, unittest
from pathlib import Path
from playwright.sync_api import sync_playwright

SCRIPT = Path(__file__).parents[1] / 'docs/energi-konkurrence/v19-review/assets/js/upstart-x-pilot.js'
NOW = '2026-12-03T12:00:00Z'
OLD = '2026-10-01T12:00:00Z'
HTML = '<section id="upstart-x-pilot" hidden><ul></ul><p data-pilot-update></p></section>'

class PilotTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p = sync_playwright().start()
        cls.browser = cls.p.chromium.launch(executable_path=os.environ.get('NDI_TEST_CHROME','C:/Program Files/Google/Chrome/Application/chrome.exe'))
    @classmethod
    def tearDownClass(cls):
        cls.browser.close(); cls.p.stop()
    def setUp(self):
        self.page = self.browser.new_page()
        self.page.route('https://pilot.test/**',lambda r:r.fulfill(body=HTML,content_type='text/html'))
        self.page.goto('https://pilot.test/selskaber/upstart.html')
        self.page.clock.install(time=__import__('datetime').datetime.fromisoformat(NOW.replace('Z','+00:00')))
        posts=[dict(post_id=str(i),author_handle='analyst',url=f'https://x.com/analyst/status/{i}',published_at=OLD,checked_at=NOW,reason='Recently approved independent analysis') for i in range(1,6)]
        self.feed=dict(kind='ndi.x.curated',updated_at=NOW,companies={'US91680M1071':dict(status='ok',checked_at=NOW,posts=posts)})
    def tearDown(self): self.page.close()
    def render(self):
        self.page.route('**/x-curated/latest.json',lambda r:r.fulfill(json=self.feed))
        self.page.add_script_tag(path=str(SCRIPT))
        self.page.wait_for_function("document.querySelector('[data-pilot-update]').textContent || document.querySelector('#upstart-x-pilot').hidden")
        self.page.wait_for_timeout(100)
        return self.page.locator('#upstart-x-pilot li').count()
    def test_old_freshly_reviewed_posts_remain_and_limit_is_four(self): self.assertEqual(self.render(),4)
    def test_stale_feed_hidden(self):
        self.feed['updated_at']=OLD; self.assertEqual(self.render(),0)
    def test_stale_company_hidden(self):
        self.feed['companies']['US91680M1071']['checked_at']=OLD; self.assertEqual(self.render(),0)
    def test_invalid_future_stale_and_duplicate_posts_excluded(self):
        posts=self.feed['companies']['US91680M1071']['posts']
        posts[0]['published_at']='not-a-date'
        posts[1]['published_at']='2026-12-04T12:00:00Z'
        posts[2]['checked_at']=OLD
        posts[4]=copy.deepcopy(posts[3])
        self.assertEqual(self.render(),1)
    def test_non_upstart_remains_hidden(self):
        self.page.goto('https://pilot.test/selskaber/nvidia.html'); self.assertEqual(self.render(),0)

if __name__=='__main__': unittest.main()
