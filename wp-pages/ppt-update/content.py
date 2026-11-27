# Content for the Nov 2026 PowerPoint gap fill (slides 1, 6, 7, 9, 10, 12, 13-16).
# Literal (old, new, count) edits per widget; build.py applies them to the repo
# copies and writes spec.json for the live deploy script.
DOCS = 'https://ausvac-mining.wsdfy.com/wp-content/uploads/ausvac-docs/'
G, Y, INK, MUT = 'rgb(43, 92, 4)', 'rgb(254, 195, 6)', 'rgb(30, 38, 34)', 'rgb(74, 82, 77)'

def card(metal, grade, year_big, month, year_exact, accent):
    return (
        '<div data-reveal="" style="background: rgb(255, 255, 255); border: 1px solid rgb(226, 229, 223); border-top: 3px solid ' + accent + '; padding: 20px 20px 18px; display: grid; gap: 8px; min-width: 0px;">'
        '<span style="font-size: 11px; font-weight: 700; letter-spacing: 0.2em; color: ' + G + ';">' + metal + ' · ' + grade + '</span>'
        '<strong style="font-size: clamp(28px, 3vw, 38px); font-weight: 800; line-height: 1; letter-spacing: -0.02em; color: ' + INK + ';">' + year_big + '</strong>'
        '<span style="font-size: 12px; line-height: 1.55; color: ' + MUT + ';"><strong style="color: ' + INK + '; font-weight: 600;">per year</strong> (A$' + year_exact + ') · A$' + month + ' per month</span></div>')

REVENUE = (
    '<div data-reveal="" data-av="revenue" style="display: grid; gap: clamp(20px, 2.6vw, 28px); background: rgb(255, 255, 255); padding: clamp(22px, 3.4vw, 40px); box-shadow: rgba(20, 26, 23, 0.08) 0px 30px 60px;">'
    '<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 340px), 1fr)); gap: 14px 48px; align-items: end;">'
    '<div style="display: grid; gap: 10px;"><div style="display: flex; align-items: center; gap: 14px;"><span style="width: 40px; height: 2px; background: ' + G + '; flex-shrink: 0;"></span><span style="font-size: 12px; font-weight: 600; letter-spacing: 0.24em; color: ' + G + ';">EXTRA REVENUE FROM MINE FLOORS</span></div>'
    '<h3 style="margin: 0px; font-size: clamp(24px, 2.6vw, 34px); font-weight: 700; line-height: 1.12; color: ' + INK + ';">What the floor material is worth</h3></div>'
    '<p style="margin: 0px; font-size: 14px; line-height: 1.8; color: ' + MUT + ';">Extra revenue on typical smaller/medium-size Australian gold and nickel mines with the Ausvac Mining PL vacuuming technology – <strong style="color: ' + INK + ';">after all costs are deducted</strong>: mine floor vacuuming, ore transportation, milling and roasting where applicable. Calculated from the typical length and width of excavations in the eight (8) projects, 2003 – 2011.</p></div>'
    '<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 230px), 1fr)); gap: 12px;">'
    + card('GOLD', '5 g/t', 'A$13.6M', '1,135,917', '13,631,005', Y)
    + card('GOLD', '62.2 g/t', 'A$190.2M', '15,845,953', '190,151,436', Y)
    + card('NICKEL', '2.0%', 'A$126.5K', '10,542', '126,499', 'rgb(201, 210, 204)')
    + card('NICKEL', '8.6%', 'A$20.2M', '1,683,052', '20,196,630', 'rgb(201, 210, 204)') +
    '</div>'
    '<div style="display: flex; flex-wrap: wrap; gap: 10px 28px; align-items: center; justify-content: space-between; border-top: 1px solid rgb(236, 238, 233); padding-top: 16px; font-size: 12px; line-height: 1.6; color: ' + MUT + ';">'
    '<span style="display: grid; gap: 2px;"><span><strong style="color: ' + INK + ';">Prices on 13 08 2026:</strong> gold US$4,387.50/oz · nickel US$16,849.60/t · AUD/USD 0.705</span>'
    '<span>Extra revenue from other metals (copper +++) recovered by vacuuming is not included.</span></span>'
    '<span style="display: flex; flex-wrap: wrap; gap: 8px;">'
    '<a href="' + DOCS + 'ausvac-gold-nickel-prices-13-08-2026.xlsx" download style="font-size: 11px; font-weight: 700; letter-spacing: 0.14em; color: ' + INK + '; text-decoration: none; border: 1.5px solid ' + INK + '; padding: 9px 14px;">CALCULATIONS (XLS) ↓</a>'
    '<a href="' + DOCS + 'ausvac-mine-floor-material-recovery-presentation-15-10-2026.pdf" target="_blank" rel="noopener" style="font-size: 11px; font-weight: 700; letter-spacing: 0.14em; color: ' + INK + '; text-decoration: none; background: ' + Y + '; padding: 10.5px 14px;">PRESENTATION (PDF) ↗</a>'
    '</span></div></div>')

STAGES_LIST = [
    ('01', 'Studies', 'Exploration, Pre-feasibility study, Feasibility study, Mineral Resources/Ore Reserves/Life of Mine Plans'),
    ('02', 'Approvals', 'Approvals and finance secured/obtained'),
    ('03', 'Development', 'Development in waste to access ore and disposal of mined waste, including diamond drill/sludge ore definition drilling cuddies'),
    ('04', 'Mining', ''),
    ('05', 'Closure', 'Rehabilitation of mined waste disposed of on surface and mine closure'),
]
STAGES = (
    '<div data-reveal="" data-av="stages" style="display: grid; gap: 18px;">'
    '<div style="display: flex; flex-wrap: wrap; align-items: baseline; justify-content: space-between; gap: 6px 24px;">'
    '<span style="font-size: 12px; font-weight: 600; letter-spacing: 0.24em; color: ' + G + ';">MINING PROJECT STAGES</span>'
    '<span style="font-size: 13px; line-height: 1.6; color: ' + MUT + '; max-width: 62ch;">Mine floor cleaning/vacuuming is globally not yet part of the mining cycle – it should be planned into the project from the studies onwards.</span></div>'
    '<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 190px), 1fr)); gap: 1px; background: rgb(214, 217, 210); border: 1px solid rgb(214, 217, 210);">'
    + ''.join('<div style="background: rgb(244, 245, 242); padding: 18px; display: grid; gap: 6px; align-content: start;"><span style="font-size: 11px; font-weight: 800; color: ' + G + ';">' + n + '</span><strong style="font-size: 15px; font-weight: 700; color: ' + INK + ';">' + t + '</strong>' + ('<span style="font-size: 12px; line-height: 1.55; color: ' + MUT + ';">' + d + '</span>' if d else '') + '</div>' for n, t, d in STAGES_LIST) +
    '</div></div>')

MACHINE_P_OLD = 'Sampling and testwork should be undertaken in support of mine designs, Feasibility studies and LOM plans. <span style="color: rgb(254, 195, 6); font-weight: 600;">Modifications to the JORC Code (2012) are needed</span> to address the challenge of potential revenue loss. Mine floor material recovery should be included in Pre-feasibility/Feasibility Studies, Ore Reserves estimation and Life of Mine Plans – and carried out while ventilation, compressed air, dewatering and all infrastructure are fully operational, not after the mine is flooded or put on care and maintenance.</p>'
MACHINE_P_NEW = 'Sampling and testwork should be undertaken in support of mine designs, Feasibility studies and LOM plans – metals/precious stones loss to mine floors should be modelled and included in project studies. The JORC Code (2012) must be applied in the context of Sections 37–41 and Table 1, and <span style="color: rgb(254, 195, 6); font-weight: 600;">modifications to the JORC Code are needed</span> to address the challenge of potential revenue loss. Mine floor material recovery should be included in Pre-feasibility/Feasibility Studies, Ore Reserves estimation and Life of Mine Plans – and carried out while ventilation, compressed air, dewatering and all infrastructure are fully operational, not after the mine is flooded or put on care and maintenance. Where appropriate, vacuuming must be introduced to new and operating mines.</p>'
CREDIT_OLD = 'Co-author Prof. Dr Simon C Dominy, Camborne School of Mines, University of Exeter</span>'
CREDIT_NEW = 'Co-author Prof. Dr Simon C Dominy FAusIMM (CP), Camborne School of Mines, University of Exeter · Member of PERC (Pan-European Reserves and Resources Reporting Committee)</span>'

STAT_ROSTER_OLD = '<span>No more than five (5) tonnes/shift in 2003; now 40 t/shift easily achievable.</span>'
STAT_ROSTER_NEW = '<span>No more than five (5) tonnes/shift in 2003; now 40 t/shift easily achievable with two (2) operators – continuous roster on one or two shifts per day, with additional vacuuming capacity available.</span>'
STAT_SAMPLE_OLD = '<span>131.9 kg in-stope decline floor sample, CNGC Harlequin, Norseman WA.</span>'
STAT_SAMPLE_NEW = '<span>131.9 kg in-stope decline floor sample, CNGC Harlequin, Norseman WA – last five (5) bottom layers taken with a small vacuum cleaner to the solid floor by Kris Biegaj (then Mining Manager), 2001.</span>'

TILE_OLD = 'backdrop-filter: blur(10px); padding: 22px; display: grid; gap: 6px;"'
TILE_NEW = 'backdrop-filter: blur(10px); padding: 22px; display: grid; gap: 6px; align-content: start;"'

HOME_STORY_OLD = '<p>The underground mine floor vacuuming technology has been successfully introduced'
HOME_STORY_NEW = '<p>House vacuuming was invented and implemented globally more than 120 years ago. The underground mine floor vacuuming technology has been successfully introduced'

BENEFITS_ANCHOR = '</div></div></div></section>'  # end of the benefit cards grid, wrapper, section
EDITS = {
    76: {
        'e62812f': [(BENEFITS_ANCHOR, '</div></div>' + REVENUE + STAGES + '</div></section>', 1)],
        'cdae0f4': [(MACHINE_P_OLD, MACHINE_P_NEW, 1), (CREDIT_OLD, CREDIT_NEW, 1)],
        '86ff3cf': [(STAT_ROSTER_OLD, STAT_ROSTER_NEW, 1), (STAT_SAMPLE_OLD, STAT_SAMPLE_NEW, 1), (TILE_OLD, TILE_NEW, 4)],
    },
    36: {
        'avprojmh': [(STAT_ROSTER_OLD, STAT_ROSTER_NEW, 1), (STAT_SAMPLE_OLD, STAT_SAMPLE_NEW, 1), (TILE_OLD, TILE_NEW, 4)],
        'avhstx:editor': [(HOME_STORY_OLD, HOME_STORY_NEW, 1)],
    },
}
