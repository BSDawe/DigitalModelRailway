"""Rewrite the railway colour guide in page_template.html (Brendan, 23 Nov 2026): a list you can open and close, one swatch per railway, ordered by trains per week (busiest
first, no counts shown); subsidiaries and interurban subsidiaries are not listed apart from their parent; railways whose track is drawn but which run no trains of their own on
the map come last. Below it, sample icons for a train, a motor train and a steamer. It does not run at every build: run it by hand when railways are added.
Usage: python3 tools/legend.py    (needs the page built: it counts trains per week in fraser_valley_1949.html with Playwright)"""
import html, json, os, re, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TPL = os.path.join(HERE, 'page_template.html')
PAGE = os.path.join(HERE, 'fraser_valley_1949.html')
JS = r"""
const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + process.argv[2]); await p.waitForFunction(() => typeof TRIPS !== 'undefined' && TRIPS.length > 0, null, {timeout: 120000});
  const r = await p.evaluate(() => { const cnt = {};
    for (const d of Object.keys(SERVICES)) { const seen = new Set();
      for (const t of activeTrips(d)) { if (t.carry || t.early || t.water || seen.has(t.id)) continue; seen.add(t.id);
        const k = t.livery || KIND_COLOR[t.kind] || t.kind; cnt[k] = (cnt[k] || 0) + 1; } }
    return cnt; });
  console.log(JSON.stringify(r)); await b.close(); })();
"""
NAME = {'cgw': 'Chicago Great Western', 'nrcr': 'Northern Railway of Costa Rica', 'cnw': 'Chicago & North Western', 'cwi': 'Chicago & Western Indiana', 'ndem': 'National Railways of Mexico', 'fcm': 'Mexican Railway', 'mnw': 'Mexico North-Western', 'tnr': 'Tehuantepec National', 'valv': 'Veracruz to Alvarado', 'mxn': 'Mexican Northern', 'cyz': 'Coahuila & Zacatecas', 'cow': 'Camargo & Western', 'mac': 'Minatitlan al Carmen', 'cbq': 'Burlington Lines', 'drg': 'Rio Grande', 'lsr': 'Louisiana Southern', 'nlg': 'North Louisiana & Gulf', 'rock': 'Rock Island', 'vgn': 'Virginian', 'wod': 'Washington & Old Dominion', 'tg': 'Tremont & Gulf', 'hbr': 'Hampton & Branchville', 'snd': 'Sandersville Railroad', 'ln': 'Louisville & Nashville', 'nc': 'Nashville, Chattanooga & St. Louis', 'tag': 'Tennessee, Alabama & Georgia', 'nal': 'Nelson & Albemarle', 'awn': 'Atlantic & Western', 'fec': 'Florida East Coast', 'cwc': 'Charleston & Western Carolina', 'cnl': 'Columbia, Newberry & Laurens', 'cln': 'Clinchfield', 'gnr': 'Georgia Northern', 'gas': 'Georgia, Ashburn, Sylvester & Camilla', 'aln': 'Albany & Northern', 'aec': 'Atlantic & East Carolina', 'apn': 'Apalachicola Northern', 'stm': 'St. Marys Railroad', 'mal': 'Mississippi & Alabama', 'mds': 'Macon, Dublin & Savannah', 'sna': 'Savannah & Atlanta', 'arf': 'Aberdeen & Rockfish', 'cadz': 'Cadiz Railroad', 'smk': 'Smoky Mountain Railroad', 'fcg': 'Fernwood, Columbia & Gulf', 'rss': 'Rockdale, Sandow & Southern', 'atn': 'Alabama, Tennessee & Northern', 'tnrr': 'Tennessee Railroad', 'gmo': 'Gulf, Mobile & Ohio', 'gaf': 'Georgia & Florida', 'cgr': 'Columbus & Greenville', 'slsf': 'Frisco', 'qap': 'Quanah, Acme & Pacific', 'mkt': 'Katy', 'mp': 'Missouri Pacific', 'mi': 'Missouri-Illinois', 'bslw': 'Beaumont, Sour Lake & Western', 'mstl': 'Minneapolis & St. Louis', 'els': 'Escanaba & Lake Superior', 'mtw': 'Montana Western', 'ris': 'Rock Island Southern', 'wfs': 'Wichita Falls & Southern', 'rsp': 'Roscoe, Snyder & Pacific', 'dnr': 'Dardanelle & Russellville', 'edw': 'El Dorado & Wesson', 'mcs': 'Moscow, Camden & San Augustine', 'apa': 'Apache', 'pmt': 'Paris & Mt. Pleasant', 'toe': 'Texas, Oklahoma & Eastern', 'dqe': 'De Queen & Eastern', 'nez': 'Nezperce', 'wbt': 'Waco, Beaumont, Trinity & Sabine', 'fom': 'Western Railway of Mexico', 'cei': 'Chicago & Eastern Illinois', 'tp': 'Texas & Pacific', 'anr': 'Angelina & Neches River', 'wov': 'Warren & Ouachita Valley', 'mpp': "Manitou & Pike's Peak", 'fer': 'Ferdinand', 'lnac': 'Louisville, New Albany & Corydon', 'dks': 'Doniphan, Kensett & Searcy', 'rgs': 'Rio Grande Southern', 'kcs': 'Kansas City Southern', 'lna': 'Louisiana & Arkansas', 'nse': 'Nacogdoches & Southeastern', 'lnw': 'Louisiana & North West', 'msv': 'Mississippi & Skuna Valley', 'kog': 'Kansas, Oklahoma & Gulf', 'sylc': 'Sylvania Central', 'lwad': 'Louisville & Wadley', 'wads': 'Wadley Southern', 'wrt': 'Wrightsville & Tennille', 'cim': 'Chicago & Illinois Midland', 'wpr': 'West Point Route', 'gar': 'Georgia Railroad', 'fcin': 'Frankfort & Cincinnati', 'onw': 'Oneida & Western', 'talb': 'Talbotton Railroad', 'lop': 'Live Oak, Perry & Gulf', 'bhse': 'Birmingham & Southeastern', 'mpa': 'Maryland & Pennsylvania', 'sct': 'Sumter & Choctaw', 'tfc': 'Trans Florida Central', 'tc': 'Tennessee Central', 'ebt': 'East Broad Top', 'pn': 'Piedmont & Northern', 'arpr': 'American Railroad of Porto Rico', 'png': 'Ponce & Guayama', 'fajd': 'Fajardo Development Co.', 'feste': 'Ferrocarriles del Este', 'co': 'Chesapeake & Ohio, Pere Marquette', 'bcg': 'Buffalo Creek & Gauley', 'ccr': "Campbell's Creek", 'kcmo': 'Kansas City, México y Oriente', 'atsf': 'Santa Fe', 'nw': 'Norfolk & Western', 'erie': 'Erie', 'dti': 'Detroit, Toledo & Ironton', 'ble': 'Bessemer & Lake Erie', 'wm': 'Western Maryland', 'monon': 'Monon (Chicago, Indianapolis & Louisville)', 'nkp': 'Nickel Plate', 'mga': 'Monongahela Railway', 'lgv': 'Ligonier Valley', 'unity': 'Unity Railways', 'lwv': 'Laurel Line (Lackawanna & Wyoming Valley)', 'sirt': 'Staten Island Rapid Transit', 'hm': 'Hudson & Manhattan', 'bo': 'Baltimore & Ohio', 'rdg': 'Reading', 'cnj': 'Central Railroad of New Jersey', 'hbt': 'Huntingdon & Broad Top Mountain', 'acl': 'Atlantic Coast Line', 'rfp': 'Richmond, Fredericksburg & Potomac', 'sal': 'Seaboard Air Line', 'sou': 'Southern Railway, with the Danville & Western and the Blue Ridge', 'prsl': 'Pennsylvania-Reading Seashore Lines', 'lirr': 'Long Island Rail Road', 'nh': 'New York, New Haven & Hartford', 'erie': 'Erie Railroad', 'nysw': 'New York, Susquehanna & Western', 'nyow': 'New York, Ontario & Western', 'dlw': 'Delaware, Lackawanna & Western', 'tpw': 'Toledo, Peoria & Western', 'gbw': 'Green Bay & Western', 'wab': 'Wabash', 'prr': 'Pennsylvania', 'ann': 'Ann Arbor', 'lv': 'Lehigh Valley', 'nstl': 'Norwood & St. Lawrence', 'npr': 'Narragansett Pier', 'sv': 'Suncook Valley', 'grsr': 'Grasse River', 'fjg': 'Fonda, Johnstown & Gloversville', 'dmir': 'Duluth, Missabe & Iron Range', 'lsi': 'Lake Superior & Ishpeming', 'ic': 'Illinois Central', 'dm': 'Detroit & Mackinac', 'asab': 'Atlanta & St. Andrews Bay', 'cofg': 'Central of Georgia', 'lvt': 'Lehigh Valley Transit (Liberty Bell Route)', 'aa': 'Arcade & Attica', 'bml': 'Belfast & Moosehead Lake', 'bm': 'Boston & Maine', 'bar': 'Bangor & Aroostook', 'sp': 'Southern Pacific', 'spf': 'Southern Pacific ferry', 'pofc': 'Prescott & Ogdensburg Ferry', 'wp': 'Western Pacific', 'cks': 'Condon, Kinzua & Southern', 'qrr': 'Quincy Railroad', 'hcr': 'Hershey Cuban Railway', 'gtr': 'Guantanamo Railroad', 'crr': 'Consolidated Railroads of Cuba', 'urh': 'United Railways of Havana', 'co': 'Chesapeake & Ohio', 'tcgb': 'Tucson, Cornelia & Gila Bend', 'mne': 'Manistee & Northeastern', 'mo': 'Manchester & Oneida', 'ssr': 'Stewartstown Railroad', 'tsr': 'Tidewater Southern', 'vs': 'Valley & Siletz', 'yw': 'Yreka Western', 'vt': 'Virginia & Truckee', 'cwr': 'California Western', 'cn': 'Canadian National', 'cp': 'Canadian Pacific', 'bcer': 'B.C. Electric', 'gn': 'Great Northern', 'pge': 'Pacific Great Eastern', 'si': 'Spokane International',
        'wpy': 'White Pass & Yukon', 'nar': 'Northern Alberta', 'np': 'Northern Pacific', 'sps': 'Spokane, Portland & Seattle', 'up': 'Union Pacific', 'milw': 'Milwaukee Road',
        'arr': 'Alaska Railroad', 'gwwd': 'Greater Winnipeg Water District', 'onr': 'Ontario Northland', 'acr': 'Algoma Central', 'nfr': 'Newfoundland Railway',
        'nyc': 'New York Central', 'dh': 'Delaware & Hudson', 'tem': 'Temiscouata', 'cgt': 'Canada & Gulf Terminal', 'rs': 'Roberval & Saguenay', 'aj': 'Alma & Jonquière',
        'tir': 'Thousand Islands', 'mcrp': 'Maritime Coal, Railway & Power', 'snl': 'Sydney & Louisburg and Cumberland Railway', 'thb': 'Toronto, Hamilton & Buffalo',
        'hlb': 'Huntsville & Lake of Bays', 'lps': 'London & Port Stanley', 'qrl': 'Quebec Railway, Light & Power', 'ter': 'Texas Electric', 'ptc': 'Portland Traction',
        'bna': 'Baltimore & Annapolis', 'cnsm': 'North Shore Line', 'cae': 'Chicago Aurora & Elgin', 'cssb': 'South Shore Line', 'rut': 'Rutland', 'mec': 'Maine Central', 'bc': 'Barre & Chelsea', 'wim': 'Washington, Idaho & Montana', 'bap': 'Butte, Anaconda & Pacific', 'cprr': 'Camas Prairie', 'irca': 'International Railways of Central America', 'panrr': 'Panama Railroad', 'fnh': 'National Railroad of Honduras', 'bam': 'Bamberger', 'pe': 'Pacific Electric', 'key': 'Key System', 'fddm': 'Fort Dodge, Des Moines & Southern', 'it': 'Illinois Terminal', 'crandic': 'Cedar Rapids & Iowa City', 'dmci': 'Des Moines & Central Iowa', 'hf': 'Potomac Edison', 'wcfn': 'Waterloo, Cedar Falls & Northern', 'ccw': 'Charles City Western'}
TRACK_ONLY = {'nsr': 'Norfolk Southern', 'lm': 'Litchfield & Madison', 'ndem': 'National Railways of Mexico', 'pw': 'Philadelphia & Western', 'prr': 'Pennsylvania', 'bm': 'Boston & Maine', 'cnw': 'Chicago & North Western', 'lv': 'Lehigh Valley',
              'bo': 'Baltimore & Ohio', 'cwi': 'Chicago & Western Indiana', 'cta': "Chicago Transit Authority ('L')", 'cgw': 'Chicago Great Western', 'union': 'Union and terminal stations'}
def main():
    with tempfile.NamedTemporaryFile('w', suffix='.js', delete=False) as f: f.write(JS); js = f.name
    out = subprocess.run(['node', js, PAGE], capture_output=True, text=True, timeout=600)
    os.unlink(js)
    cnt = json.loads(out.stdout.strip().splitlines()[-1])
    t = open(TPL).read()
    def band(k):
        for suf in ('gold', 'cream'):
            if f'--{k}-{suf}:' in t: return f'--{k}-{suf}'
        return None
    def sw(k, name):
        b = band(k)
        style = f'--c: var(--{k})' + (f'; --band: var({b})' if b else '')
        return f'<span data-k="{k}"><i class="sw rail{" banded" if b else ""}" style="{style}"></i>{html.escape(name)}</span>'
    rows = [sw(k, NAME[k]) for k, n in sorted(cnt.items(), key=lambda kv: -kv[1]) if k in NAME]
    missing = [k for k in cnt if k not in NAME]
    if missing: print('no name for', missing, file=sys.stderr)
    rows += [sw(k, nm) for k, nm in TRACK_ONLY.items() if f'--{k}:' in t and k not in cnt]
    block = ('<!-- legend:start (tools/legend.py) -->\n    <details class="rails"><summary id="guideSum">Railway colours</summary><div class="legend">' + ''.join(rows) + '</div></details>\n'
             '    <div class="legend"><span><i class="sw consist plain"></i>Train</span><span><i class="sw mixedtrain"></i>Mixed train</span><span><i class="sw motor"></i>Motor train</span><span><i class="sw boat"></i>Steamer</span></div>\n'
             '    <!-- legend:end -->')
    if '<!-- legend:start' in t: t = re.sub(r'<!-- legend:start.*?<!-- legend:end -->', lambda _: block, t, flags=re.S)
    else:
        i = t.index('    <div class="legend">\n      <span><i class="sw consist bcer"></i>'); j = t.index('</div>', i) + len('</div>')
        t = t[:i] + '    ' + block + t[j:]
    if '.sw.rail {' not in t:
        css = ('.sw.rail { width: 14px; height: 8px; border-radius: 2px; background: var(--c); } '
               '.sw.rail.banded { background: linear-gradient(var(--c) 0 30%, var(--band) 30% 70%, var(--c) 70%); }\n'
               '.sw.consist.plain { --gn: var(--muted); } .sw.mixedtrain { width: 26px; height: 7px; border-radius: 2px; background: linear-gradient(90deg, var(--loco) 0 28%, var(--paper) 28% 32%, var(--freight) 32% 62%, var(--paper) 62% 66%, var(--muted) 66%); } .sw.motor { width: 20px; height: 7px; border-radius: 2px; --gn: var(--muted); '
               'background: linear-gradient(90deg, var(--gn) 0 47%, var(--paper) 47% 53%, var(--gn) 53%); }\n'
               'details.rails summary { cursor: pointer; font: 600 12px/1.6 var(--display); color: var(--ink); list-style: revert; margin-top: 6px; }\n'
               'details.rails .legend { margin-top: 4px; }\n')
        t = t.replace('.sw.ring { width: 10px;', css + '.sw.ring { width: 10px;', 1)
    open(TPL, 'w').write(t)
    print(f'{len(rows)} railways in the guide')
if __name__ == '__main__': main()
