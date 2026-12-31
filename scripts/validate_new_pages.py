#!/usr/bin/env python3
"""Pre-commit SEO / structure validator for the two newly added tool pages."""
import json
import os
import re
import sys
from bs4 import BeautifulSoup

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NEW_PAGES = ['financial-independence-calculator.html', 'mb-to-gb-converter.html']
AD_SCRIPT = 'https://quge5.com/88/tag.min.js" data-zone="245739" async data-cfasync="false"'
PRICKLY = 'pricklyassociation.com'

errors = []
passed = 0


def check(cond, label):
    global passed
    if cond:
        passed += 1
        print('  [OK] ' + label)
    else:
        errors.append(label)
        print('  [FAIL] ' + label)


for name in NEW_PAGES:
    print('\n== %s ==' % name)
    path = os.path.join(ROOT, name)
    html = open(path, encoding='utf-8').read()
    soup = BeautifulSoup(html, 'html.parser')
    expected = 'https://www.xiake.icu/' + name

    # 1. all JSON-LD parse
    lds = soup.find_all('script', {'type': 'application/ld+json'})
    parsed = []
    ok_json = True
    for ld in lds:
        try:
            parsed.append(json.loads(ld.string or ld.get_text()))
        except Exception as e:
            ok_json = False
            print('    JSON-LD parse error: %s' % e)
    check(ok_json and len(lds) >= 2, '1. all application/ld+json parse cleanly')

    # 2. both schemas present
    types = [d.get('@type') for d in parsed]
    check('SoftwareApplication' in types and 'FAQPage' in types,
          '2. SoftwareApplication & FAQPage schemas both present')
    sa = next((d for d in parsed if d.get('@type') == 'SoftwareApplication'), {})
    check(sa.get('url') == expected, '2b. SoftwareApplication.url == %s' % expected)
    faq = next((d for d in parsed if d.get('@type') == 'FAQPage'), {})
    qa = faq.get('mainEntity', [])

    # 3. canonical & og:url
    canon = soup.find('link', rel='canonical')
    ogurl = soup.find('meta', attrs={'property': 'og:url'})
    check(bool(canon) and canon.get('href') == expected,
          '3. canonical matches actual filename')
    check(bool(ogurl) and ogurl.get('content') == expected,
          '3b. og:url matches actual filename')

    # 4. body word count >= 800
    body = soup.body
    for t in body(['script', 'style']):
        t.decompose()
    words = re.findall(r'[A-Za-z]+', body.get_text(' '))
    check(len(words) >= 800, '4. body English words = %d (>= 800)' % len(words))

    # 5. FAQPage questions and answers match visible FAQ verbatim
    h2 = soup.find('h2', string='Frequently Asked Questions')
    visible = []
    if h2:
        for h3 in h2.find_next_siblings('h3'):
            p = h3.find_next_sibling('p')
            if not p:
                break
            visible.append((h3.get_text(strip=True), p.get_text(strip=True)))
            if len(visible) == 5:
                break
    check(len(visible) == 5 and len(qa) == 5, '5a. exactly 5 FAQ entries visible and in JSON-LD')
    q_match = len(visible) == len(qa) and all(
        v[0] == q.get('name') for v, q in zip(visible, qa))
    check(q_match, '5b. FAQPage question names match visible <h3> verbatim')
    a_match = len(visible) == len(qa) and all(
        v[1] == q.get('acceptedAnswer', {}).get('text') for v, q in zip(visible, qa))
    check(a_match, '5c. FAQPage answer texts match visible <p> verbatim')
    check(len(set(v[0] for v in visible)) == 5, '5d. all 5 FAQ questions are distinct')

    # title / description / h1 semantics
    title = soup.title.get_text(strip=True) if soup.title else ''
    desc = soup.find('meta', attrs={'name': 'description'})
    h1 = soup.find('h1')
    check(bool(title and desc and h1) and len({title, desc.get('content'), h1.get_text(strip=True)}) == 3,
          'title / meta description / h1 are all present and distinct')

    # 6. both ad scripts
    check(AD_SCRIPT in html, '6a. quge5 ad script preserved verbatim')
    check(PRICKLY in html, '6b. pricklyassociation.com injection script preserved')

    # 7. no broken relative href="./xxx.html"
    hrefs = [a.get('href') for a in soup.find_all('a', href=True)
             if a.get('href', '').startswith('./') and a.get('href', '').endswith('.html')]
    broken = [h for h in hrefs if not os.path.isfile(os.path.join(ROOT, h[2:]))]
    check(not broken, '7. all relative .html links exist (checked %d, broken: %s)' % (len(hrefs), broken))

    # 8. in sitemap
    sitemap = open(os.path.join(ROOT, 'sitemap.xml'), encoding='utf-8').read()
    check('<loc>%s</loc>' % expected in sitemap, '8. URL present in sitemap.xml')

print('\n== index.html & sitemap.xml ==')
idx = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
check(PRICKLY in idx, 'index.html pricklyassociation.com script intact')
for name in NEW_PAGES:
    check('href="./%s" class="tool-item"' % name in idx,
          'index.html has tool-item card for %s' % name)
idx_soup = BeautifulSoup(idx, 'html.parser')
idx_hrefs = [a.get('href') for a in idx_soup.find_all('a', href=True)
             if a.get('href', '').startswith('./') and a.get('href', '').endswith('.html')]
idx_broken = [h for h in idx_hrefs if not os.path.isfile(os.path.join(ROOT, h[2:]))]
check(not idx_broken, 'index.html relative links all exist (broken: %s)' % idx_broken)

locs = re.findall(r'<loc>([^<]+)</loc>', sitemap)
check(len(locs) == len(set(locs)), 'sitemap has no duplicate <loc>')
html_pages = [f for f in os.listdir(ROOT) if f.endswith('.html')
              and f != 'index.html' and not re.match(r'^google[0-9a-f]+\.html$', f)]
expected_count = len(html_pages) + 1
check(len(locs) == expected_count,
      'sitemap <loc> count = %d equals tool pages %d + home 1' % (len(locs), expected_count))

print('\n%d checks passed, %d failed' % (passed, len(errors)))
if errors:
    for e in errors:
        print('  FAIL: ' + e)
    sys.exit(1)
print('ALL GREEN')
