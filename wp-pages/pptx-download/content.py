# Point 1 of Kris's 1 Dec email: publish the PowerPoint itself (with its built-in
# Excel calculations) instead of the PDF. Stable file name so a newer version can
# replace it later without changing any link.
DOCS = 'https://ausvac-mining.wsdfy.com/wp-content/uploads/ausvac-docs/'
PDF = DOCS + 'ausvac-mine-floor-material-recovery-presentation-15-10-2026.pdf'
PPTX = DOCS + 'ausvac-mine-floor-material-recovery-presentation.pptx'
EDITS = {
    76: {
        '33621ec': [
            ('<a href="' + PDF + '" class="av-sv-x9" target="_blank" rel="noopener"', '<a href="' + PPTX + '" class="av-sv-x9" download', 1),
            ('>FEATURED · PRESENTATION</span>', '>FEATURED · POWERPOINT PRESENTATION</span>', 1),
            ('Presentation by Kris Biegaj FAusIMM &amp; Prof. Simon C Dominy · updated 15 10 2026</span>',
             'Presentation by Kris Biegaj FAusIMM &amp; Prof. Simon C Dominy · Au &amp; Ni prices 13 08 2026</span>'
             '<span style="font-size: 12px; line-height: 1.6; color: rgba(255, 255, 255, 0.6);">PowerPoint (.pptx) · 9.9 MB · includes the Excel calculations</span>', 1),
            ('DOWNLOAD <span style="width: 40px;', 'DOWNLOAD POWERPOINT <span style="width: 40px;', 1),
        ],
        'e62812f': [
            ('<a href="' + PDF + '" target="_blank" rel="noopener" style=', '<a href="' + PPTX + '" download style=', 1),
            ('PRESENTATION (PDF) ↗</a>', 'PRESENTATION (PPTX) ↓</a>', 1),
        ],
    },
}
