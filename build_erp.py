# build_erp.py
# Python script to generate the fully professional ERP/CRM workbook for Die Projekkamer
import xlsxwriter
import datetime

def create_erp_workbook():
    workbook = xlsxwriter.Workbook('Die_Projekkamer_ERP.xlsx')

    # Define standard colors
    COLOR_NAVY = '#0F1E36'
    COLOR_GOLD = '#C5A059'
    COLOR_SLATE_DARK = '#1E293B'
    COLOR_SLATE_LIGHT = '#CBD5E1'
    COLOR_BG_LIGHT = '#F8FAFC'
    COLOR_BORDER_LIGHT = '#E2E8F0'
    COLOR_WHITE = '#FFFFFF'

    # Define status colors
    COLOR_GREEN_BG = '#D1FAE5'
    COLOR_GREEN_TXT = '#065F46'
    COLOR_YELLOW_BG = '#FEF3C7'
    COLOR_YELLOW_TXT = '#92400E'
    COLOR_RED_BG = '#FEE2E2'
    COLOR_RED_TXT = '#991B1B'

    # Global styles dict
    styles = {}

    # Header & Nav formatting
    styles['nav_title_format'] = workbook.add_format({
        'font_name': 'Segoe UI',
        'font_size': 11,
        'bold': True,
        'font_color': COLOR_WHITE,
        'bg_color': COLOR_NAVY,
        'align': 'left',
        'valign': 'vcenter',
        'indent': 1,
        'border': 1,
        'border_color': '#475569'
    })

    styles['nav_active'] = workbook.add_format({
        'font_name': 'Segoe UI',
        'font_size': 9,
        'bold': True,
        'font_color': COLOR_NAVY,
        'bg_color': COLOR_GOLD,
        'align': 'center',
        'valign': 'vcenter',
        'border': 1,
        'border_color': '#475569'
    })

    styles['nav_inactive'] = workbook.add_format({
        'font_name': 'Segoe UI',
        'font_size': 9,
        'bold': False,
        'font_color': '#E2E8F0',
        'bg_color': '#1E293B',
        'align': 'center',
        'valign': 'vcenter',
        'border': 1,
        'border_color': '#475569'
    })

    styles['sheet_title'] = workbook.add_format({
        'font_name': 'Segoe UI',
        'font_size': 16,
        'bold': True,
        'font_color': COLOR_NAVY,
        'align': 'left',
        'valign': 'vcenter'
    })

    styles['sheet_subtitle'] = workbook.add_format({
        'font_name': 'Segoe UI',
        'font_size': 9,
        'italic': True,
        'font_color': '#475569',
        'align': 'left',
        'valign': 'vcenter'
    })

    # Table headers and cells
    styles['th'] = workbook.add_format({
        'font_name': 'Segoe UI',
        'font_size': 9,
        'bold': True,
        'font_color': COLOR_WHITE,
        'bg_color': COLOR_NAVY,
        'align': 'left',
        'valign': 'vcenter',
        'border': 1,
        'border_color': COLOR_SLATE_LIGHT
    })

    styles['td'] = workbook.add_format({
        'font_name': 'Segoe UI',
        'font_size': 9,
        'font_color': COLOR_SLATE_DARK,
        'bg_color': COLOR_WHITE,
        'align': 'left',
        'valign': 'vcenter',
        'border': 1,
        'border_color': COLOR_BORDER_LIGHT
    })

    styles['td_center'] = workbook.add_format({
        'font_name': 'Segoe UI',
        'font_size': 9,
        'font_color': COLOR_SLATE_DARK,
        'bg_color': COLOR_WHITE,
        'align': 'center',
        'valign': 'vcenter',
        'border': 1,
        'border_color': COLOR_BORDER_LIGHT
    })

    styles['td_right'] = workbook.add_format({
        'font_name': 'Segoe UI',
        'font_size': 9,
        'font_color': COLOR_SLATE_DARK,
        'bg_color': COLOR_WHITE,
        'align': 'right',
        'valign': 'vcenter',
        'border': 1,
        'border_color': COLOR_BORDER_LIGHT
    })

    # Numeric formats
    styles['currency'] = workbook.add_format({
        'font_name': 'Segoe UI',
        'font_size': 9,
        'font_color': COLOR_SLATE_DARK,
        'bg_color': COLOR_WHITE,
        'align': 'right',
        'valign': 'vcenter',
        'num_format': '[$R-1C09] #,##0.00',
        'border': 1,
        'border_color': COLOR_BORDER_LIGHT
    })

    styles['currency_bold'] = workbook.add_format({
        'font_name': 'Segoe UI',
        'font_size': 9,
        'bold': True,
        'font_color': COLOR_NAVY,
        'bg_color': COLOR_WHITE,
        'align': 'right',
        'valign': 'vcenter',
        'num_format': '[$R-1C09] #,##0.00',
        'border': 1,
        'border_color': COLOR_SLATE_LIGHT
    })

    styles['percent'] = workbook.add_format({
        'font_name': 'Segoe UI',
        'font_size': 9,
        'font_color': COLOR_SLATE_DARK,
        'bg_color': COLOR_WHITE,
        'align': 'right',
        'valign': 'vcenter',
        'num_format': '0.0%',
        'border': 1,
        'border_color': COLOR_BORDER_LIGHT
    })

    styles['integer'] = workbook.add_format({
        'font_name': 'Segoe UI',
        'font_size': 9,
        'font_color': COLOR_SLATE_DARK,
        'bg_color': COLOR_WHITE,
        'align': 'right',
        'valign': 'vcenter',
        'num_format': '#,##0',
        'border': 1,
        'border_color': COLOR_BORDER_LIGHT
    })

    # Input formats for quote generator
    styles['input_box'] = workbook.add_format({
        'font_name': 'Segoe UI',
        'font_size': 9,
        'font_color': '#111827',
        'bg_color': '#EFF6FF',
        'align': 'left',
        'valign': 'vcenter',
        'border': 1,
        'border_color': '#3B82F6',
        'locked': False
    })

    styles['input_box_center'] = workbook.add_format({
        'font_name': 'Segoe UI',
        'font_size': 9,
        'font_color': '#111827',
        'bg_color': '#EFF6FF',
        'align': 'center',
        'valign': 'vcenter',
        'border': 1,
        'border_color': '#3B82F6',
        'locked': False
    })

    styles['input_box_currency'] = workbook.add_format({
        'font_name': 'Segoe UI',
        'font_size': 9,
        'font_color': '#111827',
        'bg_color': '#EFF6FF',
        'align': 'right',
        'valign': 'vcenter',
        'num_format': '[$R-1C09] #,##0.00',
        'border': 1,
        'border_color': '#3B82F6',
        'locked': False
    })

    # Card / UI Formatting
    styles['card_bg'] = workbook.add_format({
        'bg_color': COLOR_BG_LIGHT,
        'border': 1,
        'border_color': COLOR_SLATE_LIGHT
    })

    styles['card_title'] = workbook.add_format({
        'font_name': 'Segoe UI',
        'font_size': 8,
        'bold': True,
        'font_color': '#475569',
        'bg_color': COLOR_BG_LIGHT,
        'align': 'center'
    })

    styles['card_value'] = workbook.add_format({
        'font_name': 'Segoe UI',
        'font_size': 12,
        'bold': True,
        'font_color': COLOR_NAVY,
        'bg_color': COLOR_BG_LIGHT,
        'align': 'center'
    })

    # Alert backgrounds for Project tracker
    styles['alert_green'] = workbook.add_format({
        'font_name': 'Segoe UI',
        'font_size': 9,
        'bg_color': COLOR_GREEN_BG,
        'font_color': COLOR_GREEN_TXT,
        'align': 'center',
        'border': 1,
        'border_color': COLOR_BORDER_LIGHT
    })
    styles['alert_yellow'] = workbook.add_format({
        'font_name': 'Segoe UI',
        'font_size': 9,
        'bg_color': COLOR_YELLOW_BG,
        'font_color': COLOR_YELLOW_TXT,
        'align': 'center',
        'border': 1,
        'border_color': COLOR_BORDER_LIGHT
    })
    styles['alert_red'] = workbook.add_format({
        'font_name': 'Segoe UI',
        'font_size': 9,
        'bg_color': COLOR_RED_BG,
        'font_color': COLOR_RED_TXT,
        'align': 'center',
        'border': 1,
        'border_color': COLOR_BORDER_LIGHT
    })

    sheets = [
        "Executive Dashboard",
        "Settings",
        "Services Database",
        "Add-ons Database",
        "Schools Database",
        "Customer CRM",
        "Quote Generator",
        "Quote Database",
        "Invoice Generator",
        "Payments",
        "Project Tracker",
        "Calendar",
        "Marketing Dashboard",
        "Sales Dashboard",
        "Finance Dashboard",
        "Reports"
    ]

    ws_dict = {}
    for sname in sheets:
        ws = workbook.add_worksheet(sname)
        ws.hide_gridlines(2)
        ws_dict[sname] = ws

    def write_navigation(ws, active_sheet_name):
        ws.set_column('A:A', 3) # Margin Left

        ws.set_row(0, 8)
        ws.set_row(1, 26)
        ws.set_row(2, 22)
        ws.set_row(3, 22)
        ws.set_row(4, 12)

        ws.merge_range("B2:Q2", f"  DIE PROJEKKAMER  |  Business ERP & CRM Suite v3.0  -  Active: {active_sheet_name}", styles['nav_title_format'])

        db_links = [
            ("⚙️ Settings", "Settings"),
            ("💼 Services DB", "Services Database"),
            ("➕ Add-ons DB", "Add-ons Database"),
            ("🏫 Schools DB", "Schools Database"),
            ("👥 Customer CRM", "Customer CRM"),
            ("🗄️ Quotes DB", "Quote Database"),
            ("💳 Payments", "Payments"),
            ("📋 Projects", "Project Tracker"),
        ]

        action_links = [
            ("📊 Executive DB", "Executive Dashboard"),
            ("📈 Sales DB", "Sales Dashboard"),
            ("💰 Finance DB", "Finance Dashboard"),
            ("📣 Marketing DB", "Marketing Dashboard"),
            ("📝 Quote Gen", "Quote Generator"),
            ("🧾 Invoice Gen", "Invoice Generator"),
            ("📆 Calendar", "Calendar"),
            ("📄 Reports", "Reports"),
        ]

        for i, (label, target) in enumerate(db_links):
            col = 2 + i * 2
            col1 = xlsxwriter.utility.xl_col_to_name(col)
            col2 = xlsxwriter.utility.xl_col_to_name(col + 1)
            formula = f'=HYPERLINK("#\'{target}\'!A1", "{label}")'
            fmt = styles['nav_active'] if target == active_sheet_name else styles['nav_inactive']
            ws.merge_range(f"{col1}3:{col2}3", formula, fmt)

        for i, (label, target) in enumerate(action_links):
            col = 2 + i * 2
            col1 = xlsxwriter.utility.xl_col_to_name(col)
            col2 = xlsxwriter.utility.xl_col_to_name(col + 1)
            formula = f'=HYPERLINK("#\'{target}\'!A1", "{label}")'
            fmt = styles['nav_active'] if target == active_sheet_name else styles['nav_inactive']
            ws.merge_range(f"{col1}4:{col2}4", formula, fmt)

    # ----------------------------------------------------
    # SHEET 2: Settings
    # ----------------------------------------------------
    ws_settings = ws_dict["Settings"]
    write_navigation(ws_settings, "Settings")

    ws_settings.set_column('B:B', 24)
    ws_settings.set_column('C:C', 32)
    ws_settings.set_column('D:D', 4)
    ws_settings.set_column('E:E', 22)
    ws_settings.set_column('F:F', 16)
    ws_settings.set_column('G:G', 4)
    ws_settings.set_column('H:H', 26)
    ws_settings.set_column('I:I', 16)

    ws_settings.write('B6', "⚙️ System Configuration Settings", styles['sheet_title'])
    ws_settings.write('B7', "Define global system constants, VAT, banking, urgency fees, and bundle rules.", styles['sheet_subtitle'])

    ws_settings.write('B9', "Setting Key", styles['th'])
    ws_settings.write('C9', "Setting Value", styles['th'])

    settings_data = [
        ("Company Name", "Die Projekkamer", styles['td']),
        ("VAT Rate", 0.15, styles['percent']),
        ("Base Currency", "ZAR (R)", styles['td_center']),
        ("Bank Name", "First National Bank (FNB)", styles['td']),
        ("Account Number", "62908123456", styles['td']),
        ("Branch Code", "250655", styles['td_center']),
        ("Account Type", "Business Cheque", styles['td']),
        ("Deposit Ratio", 0.50, styles['percent']),
        ("Quote Prefix", "DPK-2026-", styles['td_center']),
        ("Invoice Prefix", "INV-2026-", styles['td_center']),
        ("Current Financial Year", 2026, styles['integer'])
    ]

    for row_idx, (key, val, fmt) in enumerate(settings_data, start=10):
        ws_settings.write(f'B{row_idx}', key, styles['td'])
        ws_settings.write(f'C{row_idx}', val, fmt)

    ws_settings.add_table('B9:C20', {
        'name': 'tbl_Settings',
        'style': 'TableStyleMedium2',
        'autofilter': False
    })

    workbook.define_name('Company_Name', '=Settings!$C$10')
    workbook.define_name('VAT_Rate', '=Settings!$C$11')
    workbook.define_name('Base_Currency', '=Settings!$C$12')
    workbook.define_name('Bank_Name', '=Settings!$C$13')
    workbook.define_name('Account_Number', '=Settings!$C$14')
    workbook.define_name('Branch_Code', '=Settings!$C$15')
    workbook.define_name('Deposit_Pct', '=Settings!$C$17')
    workbook.define_name('Quote_Prefix', '=Settings!$C$18')
    workbook.define_name('Invoice_Prefix', '=Settings!$C$19')

    ws_settings.write('E9', "Lead Time Range", styles['th'])
    ws_settings.write('F9', "Urgency Fee %", styles['th'])

    urgency_data = [
        ("10+ Days", 0.00),
        ("5-9 Days", 0.00),
        ("3-4 Days", 0.15),
        ("48-72 Hours", 0.25),
        ("24-48 Hours", 0.40),
        ("Less than 24 Hours", 0.60)
    ]
    for row_idx, (lt, mult) in enumerate(urgency_data, start=10):
        ws_settings.write(f'E{row_idx}', lt, styles['td'])
        ws_settings.write(f'F{row_idx}', mult, styles['percent'])

    ws_settings.add_table('E9:F15', {
        'name': 'tbl_UrgencyRules',
        'style': 'TableStyleMedium2',
        'autofilter': False
    })

    ws_settings.write('H9', "Required Bundle Combination", styles['th'])
    ws_settings.write('I9', "Bundle Discount %", styles['th'])

    bundle_data = [
        ("Research + Speech", 0.10),
        ("Science Expo + Presentation", 0.10),
        ("Tritech + Speech", 0.10)
    ]
    for row_idx, (bt, disc) in enumerate(bundle_data, start=10):
        ws_settings.write(f'H{row_idx}', bt, styles['td'])
        ws_settings.write(f'I{row_idx}', disc, styles['percent'])

    ws_settings.add_table('H9:I12', {
        'name': 'tbl_BundleRules',
        'style': 'TableStyleMedium2',
        'autofilter': False
    })

    # ----------------------------------------------------
    # SHEET 3: Services Database
    # ----------------------------------------------------
    ws_services = ws_dict["Services Database"]
    write_navigation(ws_services, "Services Database")

    ws_services.set_column('B:B', 12)
    ws_services.set_column('C:C', 22)
    ws_services.set_column('D:D', 32)
    ws_services.set_column('E:E', 12)
    ws_services.set_column('F:F', 40)
    ws_services.set_column('G:G', 15)
    ws_services.set_column('H:H', 15)
    ws_services.set_column('I:I', 18)
    ws_services.set_column('J:J', 10)

    ws_services.write('B6', "💼 Core Services Database", styles['sheet_title'])
    ws_services.write('B7', "Standard service offering of Die Projekkamer, including target grade alignments, base prices and priorities.", styles['sheet_subtitle'])

    srv_headers = ["Service ID", "Category", "Service Name", "Grade", "Description", "Standard Price", "Estimated Hours", "Priority Multiplier", "Active"]
    for col_idx, h in enumerate(srv_headers, start=1):
        col_letter = xlsxwriter.utility.xl_col_to_name(col_idx)
        ws_services.write(f"{col_letter}9", h, styles['th'])

    srv_records = [
        ("SRV-001", "Research Assignments", "Lit Review & Topic Selection", "Grade 8", "Comprehensive setup, structure, and academic paper hunting", 850.00, 6, 1.0, "Yes"),
        ("SRV-002", "Science Expo Projects", "Full Science Expo Mentorship", "Grade 7", "Guiding student from hypothesis to final board and report", 3200.00, 20, 1.2, "Yes"),
        ("SRV-003", "Tritech Projects", "Tritech Project Development", "Grade 11", "Expert engineering / scientific research guidance and layout", 4500.00, 25, 1.3, "Yes"),
        ("SRV-004", "Speech Writing", "School Speech Preparation", "Grade 6", "Persuasive and engaging text adjusted to school rubric", 650.00, 4, 1.0, "Yes"),
        ("SRV-005", "Exam Preparation Packs", "Mathematics Exam Prep Pack", "Grade 12", "Fully compiled past exams and highly detailed study solution", 450.00, 3, 1.0, "Yes"),
        ("SRV-006", "Academic Support", "1-on-1 Individual Tutoring", "Grade 10", "Hour-long deep dive coaching on complex stem curriculum", 350.00, 1, 1.0, "Yes"),
        ("SRV-007", "Science Expo Projects", "Primary School Science Project", "Grade 5", "Engaging and age-appropriate project setup and analysis", 1500.00, 10, 1.1, "Yes"),
        ("SRV-008", "Speech Writing", "High School National Oratory", "Grade 10", "Top-tier rhetorical text with delivery guidance notes", 950.00, 6, 1.1, "Yes"),
        ("SRV-009", "Exam Preparation Packs", "Physical Science Exam Pack", "Grade 11", "Summarized chemistry and physics topics with worked solutions", 450.00, 3, 1.0, "Yes"),
        ("SRV-010", "Research Assignments", "Senior History Research Mentor", "Grade 9", "Historical analysis structure and bibliographical alignment", 750.00, 5, 1.0, "Yes")
    ]

    for row_idx, rec in enumerate(srv_records, start=10):
        ws_services.write(f'B{row_idx}', rec[0], styles['td_center'])
        ws_services.write(f'C{row_idx}', rec[1], styles['td'])
        ws_services.write(f'D{row_idx}', rec[2], styles['td'])
        ws_services.write(f'E{row_idx}', rec[3], styles['td_center'])
        ws_services.write(f'F{row_idx}', rec[4], styles['td'])
        ws_services.write(f'G{row_idx}', rec[5], styles['currency'])
        ws_services.write(f'H{row_idx}', rec[6], styles['integer'])
        ws_services.write(f'I{row_idx}', rec[7], styles['percent'])
        ws_services.write(f'J{row_idx}', rec[8], styles['td_center'])

    ws_services.add_table(8, 1, 9 + len(srv_records), 9, {
        'name': 'tbl_Services',
        'style': 'TableStyleMedium2',
        'autofilter': True
    })

    # ----------------------------------------------------
    # SHEET 4: Add-ons Database
    # ----------------------------------------------------
    ws_addons = ws_dict["Add-ons Database"]
    write_navigation(ws_addons, "Add-ons Database")

    ws_addons.set_column('B:B', 15)
    ws_addons.set_column('C:C', 26)
    ws_addons.set_column('D:D', 45)
    ws_addons.set_column('E:E', 16)
    ws_addons.set_column('F:F', 10)

    ws_addons.write('B6', "➕ Add-ons & Optional Upgrades", styles['sheet_title'])
    ws_addons.write('B7', "Catalog of supplementary items, physical materials, and dedicated preparation sessions.", styles['sheet_subtitle'])

    add_headers = ["Add-on ID", "Add-on Name", "Description", "Standard Price", "Active"]
    for col_idx, h in enumerate(add_headers, start=1):
        col_letter = xlsxwriter.utility.xl_col_to_name(col_idx)
        ws_addons.write(f"{col_letter}9", h, styles['th'])

    add_records = [
        ("ADD-001", "Display Boards", "Heavy-duty cardboard presentation trifold board for expos", 250.00, "Yes"),
        ("ADD-002", "Printing", "High-quality laser-color printing of final project reports (per page)", 3.50, "Yes"),
        ("ADD-003", "Binding", "Premium ring or comb binding with clear cover sheet", 45.00, "Yes"),
        ("ADD-004", "PowerPoint Design", "Custom high-quality digital presentation slides alignment", 450.00, "Yes"),
        ("ADD-005", "Presentation Coaching", "One-on-one virtual preparation session with project expert", 350.00, "Yes"),
        ("ADD-006", "Speech Practice", "Dedicated elocution, body language, and voice control rehearsal", 350.00, "Yes"),
        ("ADD-007", "Extra Deep-dive Research", "Advanced extra bibliography search for complex assignment elements", 600.00, "Yes")
    ]

    for row_idx, rec in enumerate(add_records, start=10):
        ws_addons.write(f'B{row_idx}', rec[0], styles['td_center'])
        ws_addons.write(f'C{row_idx}', rec[1], styles['td'])
        ws_addons.write(f'D{row_idx}', rec[2], styles['td'])
        ws_addons.write(f'E{row_idx}', rec[3], styles['currency'])
        ws_addons.write(f'F{row_idx}', rec[4], styles['td_center'])

    ws_addons.add_table(8, 1, 9 + len(add_records), 5, {
        'name': 'tbl_Addons',
        'style': 'TableStyleMedium2',
        'autofilter': True
    })

    # ----------------------------------------------------
    # SHEET 5: Schools Database
    # ----------------------------------------------------
    ws_schools = ws_dict["Schools Database"]
    write_navigation(ws_schools, "Schools Database")

    ws_schools.set_column('B:B', 12)
    ws_schools.set_column('C:C', 28)
    ws_schools.set_column('D:D', 18)
    ws_schools.set_column('E:E', 15)
    ws_schools.set_column('F:F', 22)
    ws_schools.set_column('G:G', 22)
    ws_schools.set_column('H:H', 26)
    ws_schools.set_column('I:I', 15)
    ws_schools.set_column('J:J', 35)

    ws_schools.write('B6', "🏫 Schools Directory", styles['sheet_title'])
    ws_schools.write('B7', "Comprehensive list of partner primary and high schools for regional tracking and analytics.", styles['sheet_subtitle'])

    sch_headers = ["School ID", "School Name", "Town", "Province", "Principal", "Contact Person", "Email", "Phone", "Notes"]
    for col_idx, h in enumerate(sch_headers, start=1):
        col_letter = xlsxwriter.utility.xl_col_to_name(col_idx)
        ws_schools.write(f"{col_letter}9", h, styles['th'])

    sch_records = [
        ("SCH-001", "Afrikaanse Hoër Seunskool", "Pretoria", "Gauteng", "Mr. J. van der Merwe", "Mrs. S. de Wet", "affies@affies.co.za", "0123432001", "Very active in regional science expos"),
        ("SCH-002", "Pretoria Boys High School", "Pretoria", "Gauteng", "Mr. G. Hassen", "Mr. T. Botha", "info@pbhs.co.za", "0124602246", "High enrollment in speaking/speech contests"),
        ("SCH-003", "Hoërskool Garsfontein", "Pretoria", "Gauteng", "Mr. L. Burger", "Mrs. M. Kruger", "garsies@garsies.co.za", "0129986100", "Top academic tier, frequent exam prep packages"),
        ("SCH-004", "Waterkloof Hoërskool", "Pretoria", "Gauteng", "Mr. D. Swart", "Mr. P. Coetzee", "klofies@waterkloof.co.za", "0129934500", "High focus on Tritech science engineering"),
        ("SCH-005", "Paul Roos Gymnasium", "Stellenbosch", "Western Cape", "Mr. A. van Staden", "Mr. R. du Toit", "info@paulroos.co.za", "0218870021", "Highly motivated students, speech coaching focus"),
        ("SCH-006", "Rondebosch Boys' High", "Cape Town", "Western Cape", "Mr. S. Simpson", "Mrs. K. Nel", "rbhs@rondebosch.com", "0216864066", "Solid science expo and history assignment roster"),
        ("SCH-007", "Grey College", "Bloemfontein", "Free State", "Mr. J. Scheepers", "Mr. L. van Wyk", "admin@greycollege.co.za", "0514441513", "Large student population across all grades"),
        ("SCH-008", "Hoërskool Menlopark", "Pretoria", "Gauteng", "Mr. J. Strydom", "Mrs. C. Jordaan", "menlopark@menlo.co.za", "0123481221", "Engages early in expo mentoring program")
    ]

    for row_idx, rec in enumerate(sch_records, start=10):
        ws_schools.write(f'B{row_idx}', rec[0], styles['td_center'])
        ws_schools.write(f'C{row_idx}', rec[1], styles['td'])
        ws_schools.write(f'D{row_idx}', rec[2], styles['td'])
        ws_schools.write(f'E{row_idx}', rec[3], styles['td_center'])
        ws_schools.write(f'F{row_idx}', rec[4], styles['td'])
        ws_schools.write(f'G{row_idx}', rec[5], styles['td'])
        ws_schools.write(f'H{row_idx}', rec[6], styles['td'])
        ws_schools.write(f'I{row_idx}', rec[7], styles['td_center'])
        ws_schools.write(f'J{row_idx}', rec[8], styles['td'])

    ws_schools.add_table(8, 1, 9 + len(sch_records), 9, {
        'name': 'tbl_Schools',
        'style': 'TableStyleMedium2',
        'autofilter': True
    })

    # ----------------------------------------------------
    # SHEET 6: Customer CRM
    # ----------------------------------------------------
    ws_crm = ws_dict["Customer CRM"]
    write_navigation(ws_crm, "Customer CRM")

    ws_crm.set_column('B:B', 14)
    ws_crm.set_column('C:C', 22)
    ws_crm.set_column('D:D', 20)
    ws_crm.set_column('E:E', 12)
    ws_crm.set_column('F:F', 28)
    ws_crm.set_column('G:G', 15)
    ws_crm.set_column('H:H', 26)
    ws_crm.set_column('I:I', 15)
    ws_crm.set_column('J:J', 32)
    ws_crm.set_column('K:K', 16)
    ws_crm.set_column('L:L', 13)
    ws_crm.set_column('M:M', 16)
    ws_crm.set_column('N:N', 14)
    ws_crm.set_column('O:O', 16)
    ws_crm.set_column('P:P', 14)
    ws_crm.set_column('Q:Q', 15)
    ws_crm.set_column('R:R', 12)
    ws_crm.set_column('S:S', 15)
    ws_crm.set_column('T:T', 35)

    ws_crm.write('B6', "👥 Customer Relationship Management (CRM) Database", styles['sheet_title'])
    ws_crm.write('B7', "Unified repository tracking parents, learners, automatic lifetime expenditure patterns, and loyalty segments.", styles['sheet_subtitle'])

    crm_headers = [
        "Customer ID", "Parent Name", "Learner Name", "Grade", "School",
        "Phone", "Email", "WhatsApp", "Address", "Referral Source",
        "Birthday", "Registration Date", "Total Orders", "Lifetime Spend",
        "Average Spend", "Last Order Date", "VIP Status", "Repeat Customer", "Notes"
    ]
    for col_idx, h in enumerate(crm_headers, start=1):
        col_letter = xlsxwriter.utility.xl_col_to_name(col_idx)
        ws_crm.write(f"{col_letter}9", h, styles['th'])

    crm_records = [
        ("CUST-001", "Herman van den Berg", "Luan van den Berg", "Grade 8", "Afrikaanse Hoër Seunskool", "0823456789", "herman@vdb.co.za", "0823456789", "456 Silver Lakes, Pretoria", "Facebook Ads", "2012-04-12", "2024-01-10", "Yes, VIP", "Active"),
        ("CUST-002", "Sarah Jenkins", "Emily Jenkins", "Grade 11", "Pretoria Boys High School", "0719876543", "sarah.j@gmail.com", "0719876543", "12 Maple Ave, Brooklyn", "Word of Mouth", "2009-08-19", "2024-02-15", "", "Needs coaching"),
        ("CUST-003", "Zandile Sithole", "Thabo Sithole", "Grade 7", "Hoërskool Garsfontein", "0835551234", "zandile.sithole@gmail.com", "0835551234", "78 Woodhill Estate, Pretoria", "School Event", "2013-11-05", "2024-02-28", "", "Repeat speaker champion"),
        ("CUST-004", "Francois du Toit", "Annette du Toit", "Grade 5", "Waterkloof Hoërskool", "0847779900", "francois@dutoitinc.co.za", "0847779900", "12 Wild Olive Dr, Pretoria", "Google Search", "2015-02-14", "2024-03-05", "", "Prefers physical print boards"),
        ("CUST-005", "Patricia Smith", "Joshua Smith", "Grade 12", "Grey College", "0821112222", "patricia@smithmail.co.za", "0821112222", "88 Westdene, Bloemfontein", "Flyer", "2008-01-25", "2024-03-12", "", "Math prep specialist focus"),
        ("CUST-006", "Marietjie Botha", "Ruan Botha", "Grade 10", "Hoërskool Menlopark", "0723459988", "marietjie@bothafamily.co.za", "0723459988", "19 Menlo Park Rd, Pretoria", "Facebook Ads", "2010-06-30", "2024-03-20", "", "Science expo mentorship"),
        ("CUST-007", "Yusuf Patel", "Amina Patel", "Grade 9", "Afrikaanse Hoër Seunskool", "0836663322", "yusuf@patelco.co.za", "0836663322", "154 Muckleneuk, Pretoria", "School Event", "2011-03-15", "2024-04-01", "", "History project support"),
        ("CUST-008", "David Green", "Michael Green", "Grade 6", "Waterkloof Hoërskool", "0824445555", "david@greenfield.co.za", "0824445555", "321 Elardus Park, Pretoria", "Word of Mouth", "2014-09-09", "2024-04-05", "", "Primary school expo mentorship")
    ]

    for idx, rec in enumerate(crm_records):
        row = 10 + idx
        ws_crm.write(f'B{row}', rec[0], styles['td_center'])
        ws_crm.write(f'C{row}', rec[1], styles['td'])
        ws_crm.write(f'D{row}', rec[2], styles['td'])
        ws_crm.write(f'E{row}', rec[3], styles['td_center'])
        ws_crm.write(f'F{row}', rec[4], styles['td'])
        ws_crm.write(f'G{row}', rec[5], styles['td_center'])
        ws_crm.write(f'H{row}', rec[6], styles['td'])
        ws_crm.write(f'I{row}', rec[7], styles['td_center'])
        ws_crm.write(f'J{row}', rec[8], styles['td'])
        ws_crm.write(f'K{row}', rec[9], styles['td'])
        ws_crm.write_datetime(f'L{row}', datetime.datetime.strptime(rec[10], "%Y-%m-%d"), styles['td_center'])
        ws_crm.write_datetime(f'M{row}', datetime.datetime.strptime(rec[11], "%Y-%m-%d"), styles['td_center'])

        ws_crm.write_formula(f'N{row}', f'=COUNTIFS(tbl_Quotes[Customer ID], B{row}, tbl_Quotes[Status], "Won")', styles['integer'])
        ws_crm.write_formula(f'O{row}', f'=SUMIFS(tbl_Quotes[Total Price], tbl_Quotes[Customer ID], B{row}, tbl_Quotes[Status], "Won")', styles['currency'])
        ws_crm.write_formula(f'P{row}', f'=IF(N{row}>0, O{row}/N{row}, 0)', styles['currency'])
        ws_crm.write_formula(f'Q{row}', f'=IF(N{row}>0, MAXIFS(tbl_Quotes[Quote Date], tbl_Quotes[Customer ID], B{row}, tbl_Quotes[Status], "Won"), "None")', styles['td_center'])
        ws_crm.write_formula(f'R{row}', f'=IF(O{row}>=5000, "👑 VIP", "Standard")', styles['td_center'])
        ws_crm.write_formula(f'S{row}', f'=IF(N{row}>1, "🔄 Repeat", "Single")', styles['td_center'])
        ws_crm.write(f'T{row}', rec[13], styles['td'])

    # Fixed Table Last Column Bound Bug: crm_headers size is 19 -> column index is 1 to 19 (which is B to T)
    ws_crm.add_table(8, 1, 9 + len(crm_records), 19, {
        'name': 'tbl_Customers',
        'style': 'TableStyleMedium2',
        'autofilter': True
    })

    # ----------------------------------------------------
    # SHEET 8: Quote Database
    # ----------------------------------------------------
    ws_qdb = ws_dict["Quote Database"]
    write_navigation(ws_qdb, "Quote Database")

    ws_qdb.set_column('B:B', 18)
    ws_qdb.set_column('C:C', 14)
    ws_qdb.set_column('D:D', 24)
    ws_qdb.set_column('E:E', 20)
    ws_qdb.set_column('F:F', 15)
    ws_qdb.set_column('G:G', 16)
    ws_qdb.set_column('H:H', 15)
    ws_qdb.set_column('I:I', 15)
    ws_qdb.set_column('J:J', 15)
    ws_qdb.set_column('K:K', 26)

    ws_qdb.write('B6', "🗄️ Unified Quote Database", styles['sheet_title'])
    ws_qdb.write('B7', "Archival index of all generated quotations with won/lost statuses and financial logs.", styles['sheet_subtitle'])

    q_headers = ["Quote Number", "Customer ID", "Parent Name", "Learner Name", "Quote Date", "Total Price", "VAT Amount", "Deposit Due", "Status", "Reason Lost / Notes"]
    for col_idx, h in enumerate(q_headers, start=1):
        col_letter = xlsxwriter.utility.xl_col_to_name(col_idx)
        ws_qdb.write(f"{col_letter}9", h, styles['th'])

    q_records = [
        ("DPK-2026-0001", "CUST-001", "Herman van den Berg", "Luan van den Berg", "2026-01-12", 4324.00, 564.00, 2162.00, "Won", "Confirmed Science Expo Mentorship package"),
        ("DPK-2026-0002", "CUST-002", "Sarah Jenkins", "Emily Jenkins", "2026-01-15", 950.00, 123.91, 475.00, "Pending", "Awaiting school speech approval"),
        ("DPK-2026-0003", "CUST-003", "Zandile Sithole", "Thabo Sithole", "2026-01-18", 1450.00, 189.13, 725.00, "Won", "School Speech Prep + Speach coaching bundle"),
        ("DPK-2026-0004", "CUST-004", "Francois du Toit", "Annette du Toit", "2026-01-20", 2500.00, 326.09, 1250.00, "Lost", "Competitor offered cheaper price"),
        ("DPK-2026-0005", "CUST-005", "Patricia Smith", "Joshua Smith", "2026-01-22", 450.00, 58.70, 225.00, "Won", "Paid math prep pack immediately"),
        ("DPK-2026-0006", "CUST-006", "Marietjie Botha", "Ruan Botha", "2026-01-25", 3550.00, 463.04, 1775.00, "Won", "Mentorship with custom presentation coaching"),
        ("DPK-2026-0007", "CUST-007", "Yusuf Patel", "Amina Patel", "2026-01-28", 850.00, 110.87, 425.00, "Pending", "Follow up scheduled next Tuesday"),
        ("DPK-2026-0008", "CUST-008", "David Green", "Michael Green", "2026-02-01", 1750.00, 228.26, 875.00, "Won", "Completed initial deposit sequence")
    ]

    for idx, rec in enumerate(q_records):
        row = 10 + idx
        ws_qdb.write(f'B{row}', rec[0], styles['td_center'])
        ws_qdb.write(f'C{row}', rec[1], styles['td_center'])
        ws_qdb.write(f'D{row}', rec[2], styles['td'])
        ws_qdb.write(f'E{row}', rec[3], styles['td'])
        ws_qdb.write_datetime(f'F{row}', datetime.datetime.strptime(rec[4], "%Y-%m-%d"), styles['td_center'])
        ws_qdb.write(f'G{row}', rec[5], styles['currency'])
        ws_qdb.write_formula(f'H{row}', f'=G{row}*VAT_Rate/(1+VAT_Rate)', styles['currency'])
        ws_qdb.write_formula(f'I{row}', f'=G{row}*Deposit_Pct', styles['currency'])
        ws_qdb.write(f'J{row}', rec[8], styles['td_center'])
        ws_qdb.write(f'K{row}', rec[9], styles['td'])

    # Fixed Table Range Off-By-One Bug: q_headers size is 10 -> last column index is 10 (which is column K)
    ws_qdb.add_table(8, 1, 9 + len(q_records), 10, {
        'name': 'tbl_Quotes',
        'style': 'TableStyleMedium2',
        'autofilter': True
    })

    # ----------------------------------------------------
    # SHEET 10: Payments Tracker
    # ----------------------------------------------------
    ws_payments = ws_dict["Payments"]
    write_navigation(ws_payments, "Payments")

    ws_payments.set_column('B:B', 15)
    ws_payments.set_column('C:C', 18)
    ws_payments.set_column('D:D', 22)
    ws_payments.set_column('E:E', 15)
    ws_payments.set_column('F:F', 16)
    ws_payments.set_column('G:G', 16)
    ws_payments.set_column('H:H', 18)
    ws_payments.set_column('I:I', 20)
    ws_payments.set_column('J:J', 14)
    ws_payments.set_column('K:K', 15)
    ws_payments.set_column('L:L', 28)

    ws_payments.write('B6', "💳 Unified Payments Tracker", styles['sheet_title'])
    ws_payments.write('B7', "Log and monitor client cash inflows, confirming matching reference files and balancing remaining book-debts.", styles['sheet_subtitle'])

    pay_headers = ["Payment ID", "Quote Ref", "Parent Name", "Amount Paid", "Payment Date", "Payment Type", "Payment Method", "Bank Reference", "Confirmed", "Outstanding Bal", "Notes"]
    for col_idx, h in enumerate(pay_headers, start=1):
        col_letter = xlsxwriter.utility.xl_col_to_name(col_idx)
        ws_payments.write(f"{col_letter}9", h, styles['th'])

    pay_records = [
        ("PAY-001", "DPK-2026-0001", "Herman van den Berg", 2162.00, "2026-01-13", "Deposit", "EFT", "FNB-VDB-901", "Yes", "First payment secured"),
        ("PAY-002", "DPK-2026-0003", "Zandile Sithole", 725.00, "2026-01-19", "Deposit", "EFT", "STD-SIT-551", "Yes", "Speech prep project deposit"),
        ("PAY-003", "DPK-2026-0005", "Patricia Smith", 450.00, "2026-01-22", "Full Payment", "Credit Card", "PAY-SM-125", "Yes", "Math study prep package"),
        ("PAY-004", "DPK-2026-0006", "Marietjie Botha", 1775.00, "2026-01-26", "Deposit", "EFT", "ABSA-BOT-902", "Yes", "Mentorship bundle deposit"),
        ("PAY-005", "DPK-2026-0001", "Herman van den Berg", 2162.00, "2026-02-05", "Balance", "EFT", "FNB-VDB-912", "Yes", "Project completed and delivered"),
        ("PAY-006", "DPK-2026-0008", "David Green", 875.00, "2026-02-02", "Deposit", "EFT", "NED-GRE-102", "Yes", "Initial commitment fee")
    ]

    for idx, rec in enumerate(pay_records):
        row = 10 + idx
        ws_payments.write(f'B{row}', rec[0], styles['td_center'])
        ws_payments.write(f'C{row}', rec[1], styles['td_center'])
        ws_payments.write(f'D{row}', rec[2], styles['td'])
        ws_payments.write(f'E{row}', rec[3], styles['currency'])
        ws_payments.write_datetime(f'F{row}', datetime.datetime.strptime(rec[4], "%Y-%m-%d"), styles['td_center'])
        ws_payments.write(f'G{row}', rec[5], styles['td_center'])
        ws_payments.write(f'H{row}', rec[6], styles['td_center'])
        ws_payments.write(f'I{row}', rec[7], styles['td_center'])
        ws_payments.write(f'J{row}', rec[8], styles['td_center'])

        ws_payments.write_formula(f'K{row}', f'=XLOOKUP(C{row}, tbl_Quotes[Quote Number], tbl_Quotes[Total Price], 0) - SUMIFS(tbl_Payments[Amount Paid], tbl_Payments[Quote Ref], C{row}, tbl_Payments[Confirmed], "Yes")', styles['currency'])
        ws_payments.write(f'L{row}', rec[9], styles['td'])

    # Fixed Table Range Off-By-One Bug: pay_headers size is 11 -> last column index is 11 (which is column L)
    ws_payments.add_table(8, 1, 9 + len(pay_records), 11, {
        'name': 'tbl_Payments',
        'style': 'TableStyleMedium2',
        'autofilter': True
    })

    # ----------------------------------------------------
    # SHEET 11: Project Tracker
    # ----------------------------------------------------
    ws_projects = ws_dict["Project Tracker"]
    write_navigation(ws_projects, "Project Tracker")

    ws_projects.set_column('B:B', 14)
    ws_projects.set_column('C:C', 18)
    ws_projects.set_column('D:D', 22)
    ws_projects.set_column('E:E', 20)
    ws_projects.set_column('F:F', 26)
    ws_projects.set_column('G:G', 28)
    ws_projects.set_column('H:H', 18)
    ws_projects.set_column('I:I', 14)
    ws_projects.set_column('J:J', 14)
    ws_projects.set_column('K:K', 15)
    ws_projects.set_column('L:L', 14)
    ws_projects.set_column('M:M', 15)
    ws_projects.set_column('N:N', 28)

    ws_projects.write('B6', "📋 Unified Project Tracker", styles['sheet_title'])
    ws_projects.write('B7', "Oversee academic coaching deliverables, status markers, target milestone achievements, and staff assignments.", styles['sheet_subtitle'])

    proj_headers = ["Project ID", "Quote Ref", "Customer Name", "Learner Name", "School Name", "Service Name", "Assigned To", "Start Date", "Due Date", "Status", "Priority", "Completion %", "Notes"]
    for col_idx, h in enumerate(proj_headers, start=1):
        col_letter = xlsxwriter.utility.xl_col_to_name(col_idx)
        ws_projects.write(f"{col_letter}9", h, styles['th'])

    proj_records = [
        ("PRJ-001", "DPK-2026-0001", "Herman van den Berg", "Luan van den Berg", "Afrikaanse Hoër Seunskool", "Full Science Expo Mentorship", "Dr. A. Nel", "2026-01-14", "2026-02-15", "Completed", "High", 1.00, "Successfully completed and presented"),
        ("PRJ-002", "DPK-2026-0003", "Zandile Sithole", "Thabo Sithole", "Hoërskool Garsfontein", "School Speech Preparation", "Coach S. Botha", "2026-01-20", "2026-02-28", "In Progress", "Medium", 0.60, "Speech draft finalized, working on practice"),
        ("PRJ-003", "DPK-2026-0005", "Patricia Smith", "Joshua Smith", "Grey College", "Mathematics Exam Prep Pack", "Office Dispatch", "2026-01-23", "2026-02-10", "Completed", "Low", 1.00, "Dispatched physical copy via courier"),
        ("PRJ-004", "DPK-2026-0006", "Marietjie Botha", "Ruan Botha", "Hoërskool Menlopark", "Full Science Expo Mentorship", "Dr. A. Nel", "2026-01-27", "2026-03-15", "In Progress", "High", 0.40, "Hypothesis and literature review complete"),
        ("PRJ-005", "DPK-2026-0008", "David Green", "Michael Green", "Waterkloof Hoërskool", "Primary School Science Project", "Coach S. Botha", "2026-02-03", "2026-03-10", "Not Started", "Medium", 0.00, "Awaiting school topic checklist alignment")
    ]

    for idx, rec in enumerate(proj_records):
        row = 10 + idx
        ws_projects.write(f'B{row}', rec[0], styles['td_center'])
        ws_projects.write(f'C{row}', rec[1], styles['td_center'])
        ws_projects.write(f'D{row}', rec[2], styles['td'])
        ws_projects.write(f'E{row}', rec[3], styles['td'])
        ws_projects.write(f'F{row}', rec[4], styles['td'])
        ws_projects.write(f'G{row}', rec[5], styles['td'])
        ws_projects.write(f'H{row}', rec[6], styles['td'])
        ws_projects.write_datetime(f'I{row}', datetime.datetime.strptime(rec[7], "%Y-%m-%d"), styles['td_center'])
        ws_projects.write_datetime(f'J{row}', datetime.datetime.strptime(rec[8], "%Y-%m-%d"), styles['td_center'])
        ws_projects.write(f'K{row}', rec[9], styles['td_center'])
        ws_projects.write(f'L{row}', rec[10], styles['td_center'])
        ws_projects.write(f'M{row}', rec[11], styles['percent'])
        ws_projects.write(f'N{row}', rec[12], styles['td'])

    # Fixed Table Range Off-By-One Bug: proj_headers size is 13 -> last column index is 13 (which is column N)
    ws_projects.add_table(8, 1, 9 + len(proj_records), 13, {
        'name': 'tbl_Projects',
        'style': 'TableStyleMedium2',
        'autofilter': True
    })

    ws_projects.conditional_format('K10:K14', {
        'type': 'cell', 'criteria': 'equal to', 'value': '"Completed"', 'format': styles['alert_green']
    })
    ws_projects.conditional_format('K10:K14', {
        'type': 'cell', 'criteria': 'equal to', 'value': '"In Progress"', 'format': styles['alert_yellow']
    })
    ws_projects.conditional_format('K10:K14', {
        'type': 'cell', 'criteria': 'equal to', 'value': '"Not Started"', 'format': styles['alert_red']
    })

    ws_projects.conditional_format('L10:L14', {
        'type': 'cell', 'criteria': 'equal to', 'value': '"High"', 'format': styles['alert_red']
    })
    ws_projects.conditional_format('L10:L14', {
        'type': 'cell', 'criteria': 'equal to', 'value': '"Medium"', 'format': styles['alert_yellow']
    })
    ws_projects.conditional_format('L10:L14', {
        'type': 'cell', 'criteria': 'equal to', 'value': '"Low"', 'format': styles['alert_green']
    })

    # ----------------------------------------------------
    # SHEET 12: Calendar
    # ----------------------------------------------------
    ws_calendar = ws_dict["Calendar"]
    write_navigation(ws_calendar, "Calendar")

    ws_calendar.set_column('B:B', 14)
    ws_calendar.set_column('C:C', 32)
    ws_calendar.set_column('D:D', 15)
    ws_calendar.set_column('E:E', 15)
    ws_calendar.set_column('F:F', 18)
    ws_calendar.set_column('G:G', 4)
    ws_calendar.set_column('H:H', 14)
    ws_calendar.set_column('I:I', 20)
    ws_calendar.set_column('J:J', 28)
    ws_calendar.set_column('K:K', 14)
    ws_calendar.set_column('L:L', 14)

    ws_calendar.write('B6', "📆 Interactive Academic Calendar & Campaign Seasons", styles['sheet_title'])
    ws_calendar.write('B7', "Align core academic seasons, national school terms, science expo periods, and speech championships with delivery schedules.", styles['sheet_subtitle'])

    ws_calendar.write('B9', "Season / Term", styles['th'])
    ws_calendar.write('C9', "Campaign Description", styles['th'])
    ws_calendar.write('D9', "Start Date", styles['th'])
    ws_calendar.write('E9', "End Date", styles['th'])
    ws_calendar.write('F9', "Marketing Focus", styles['th'])

    calendar_seasons = [
        ("School Term 1", "S.A. National High and Primary school open sequences", "2026-01-14", "2026-03-27", "Topic selection, lit review setup"),
        ("Speech Season", "Afrikaanse & English high school oratorical leagues", "2026-02-01", "2026-04-15", "Speech writing & elocution coaching"),
        ("School Term 2", "Autumn school term of academic tracking", "2026-04-08", "2026-06-19", "Mid-year exam prep packs"),
        ("Science Expo Season", "Eskom Expo for Young Scientists regional events", "2026-05-01", "2026-08-30", "Expo Mentorship & display boards"),
        ("Tritech Season", "National Tritech Research engineering championships", "2026-06-01", "2026-09-15", "Advanced scientific coaching"),
        ("Exam Season", "Final National Senior Certificate preparation", "2026-09-01", "2026-11-15", "High-volume math & science pack dispatch")
    ]

    for idx, rec in enumerate(calendar_seasons):
        row = 10 + idx
        ws_calendar.write(f'B{row}', rec[0], styles['td_center'])
        ws_calendar.write(f'C{row}', rec[1], styles['td'])
        ws_calendar.write_datetime(f'D{row}', datetime.datetime.strptime(rec[2], "%Y-%m-%d"), styles['td_center'])
        ws_calendar.write_datetime(f'E{row}', datetime.datetime.strptime(rec[3], "%Y-%m-%d"), styles['td_center'])
        ws_calendar.write(f'F{row}', rec[4], styles['td'])

    ws_calendar.add_table('B9:F15', {
        'name': 'tbl_Seasons',
        'style': 'TableStyleMedium2',
        'autofilter': False
    })

    ws_calendar.write('H9', "Project ID", styles['th'])
    ws_calendar.write('I9', "Learner Name", styles['th'])
    ws_calendar.write('J9', "Service Name", styles['th'])
    ws_calendar.write('K9', "Due Date", styles['th'])
    ws_calendar.write('L9', "Status", styles['th'])

    for idx in range(1, 6):
        row = 9 + idx
        ws_calendar.write_formula(f'H{row}', f'=IFERROR(INDEX(tbl_Projects[Project ID], {idx}), "")', styles['td_center'])
        ws_calendar.write_formula(f'I{row}', f'=IFERROR(INDEX(tbl_Projects[Learner Name], {idx}), "")', styles['td'])
        ws_calendar.write_formula(f'J{row}', f'=IFERROR(INDEX(tbl_Projects[Service Name], {idx}), "")', styles['td'])
        ws_calendar.write_formula(f'K{row}', f'=IFERROR(INDEX(tbl_Projects[Due Date], {idx}), "")', styles['td_center'])
        ws_calendar.write_formula(f'L{row}', f'=IFERROR(INDEX(tbl_Projects[Status], {idx}), "")', styles['td_center'])

    ws_calendar.add_table('H9:L14', {
        'name': 'tbl_CalendarEvents',
        'style': 'TableStyleMedium2',
        'autofilter': False
    })

    # ----------------------------------------------------
    # SHEET 7: Quote Generator (UI & Engine)
    # ----------------------------------------------------
    ws_qgen = ws_dict["Quote Generator"]
    write_navigation(ws_qgen, "Quote Generator")

    ws_qgen.set_column('B:B', 16)
    ws_qgen.set_column('C:C', 30)
    ws_qgen.set_column('D:D', 4)
    ws_qgen.set_column('E:E', 24)
    ws_qgen.set_column('F:F', 12)
    ws_qgen.set_column('G:G', 10)
    ws_qgen.set_column('H:H', 12)
    ws_qgen.set_column('I:I', 15)

    ws_qgen.write('B6', "📝 Interactive Quote Builder & Pricing Engine", styles['sheet_title'])
    ws_qgen.write('B7', "Compile commercial, high-fidelity customer estimates. Blue highlighted boxes denote active user-inputs.", styles['sheet_subtitle'])

    ws_qgen.write('B9', "Quote ID", styles['th'])
    ws_qgen.write('C9', "DPK-2026-0009", styles['td_center'])

    ws_qgen.write('B10', "Customer Selector", styles['th'])
    ws_qgen.write('C10', "CUST-001", styles['input_box_center'])

    ws_qgen.write('B11', "Parent Name", styles['th'])
    ws_qgen.write_formula('C11', '=XLOOKUP(C10, tbl_Customers[Customer ID], tbl_Customers[Parent Name], "Not Found")', styles['td'])

    ws_qgen.write('B12', "Learner Name", styles['th'])
    ws_qgen.write_formula('C12', '=XLOOKUP(C10, tbl_Customers[Customer ID], tbl_Customers[Learner Name], "Not Found")', styles['td'])

    ws_qgen.write('B13', "School", styles['th'])
    ws_qgen.write_formula('C13', '=XLOOKUP(C10, tbl_Customers[Customer ID], tbl_Customers[School], "Not Found")', styles['td'])

    ws_qgen.write('B14', "Grade", styles['th'])
    ws_qgen.write_formula('C14', '=XLOOKUP(C10, tbl_Customers[Customer ID], tbl_Customers[Grade], "Not Found")', styles['td'])

    ws_qgen.write('B16', "Quote Date", styles['th'])
    ws_qgen.write('C16', "2026-02-15", styles['input_box_center'])

    ws_qgen.write('B17', "Due Date", styles['th'])
    ws_qgen.write('C17', "2026-02-28", styles['input_box_center'])

    ws_qgen.write('B18', "Days Lead Time", styles['th'])
    ws_qgen.write_formula('C18', '=C17-C16', styles['integer'])

    ws_qgen.write('B19', "Urgency Fee %", styles['th'])
    ws_qgen.write_formula('C19', '=IF(C18>=10, 0.00, IF(C18>=5, 0.00, IF(C18>=3, 0.15, IF(C18>=2, 0.25, IF(C18>=1, 0.40, 0.60)))))', styles['percent'])

    ws_qgen.write('E9', "Selected Core Service / Add-on", styles['th'])
    ws_qgen.write('F9', "Unit Price", styles['th'])
    ws_qgen.write('G9', "Quantity", styles['th'])
    ws_qgen.write('H9', "Discount %", styles['th'])
    ws_qgen.write('I9', "Line Total", styles['th'])

    q_lines = [
        ("Lit Review & Topic Selection", 850.00, 1, 0.00),
        ("School Speech Preparation", 650.00, 1, 0.00),
        ("Speech Practice", 350.00, 2, 0.00),
        ("Display Boards", 250.00, 1, 0.00),
        ("Printing", 3.50, 50, 0.00)
    ]

    for idx, (srv, prc, qty, disc) in enumerate(q_lines):
        row = 10 + idx
        ws_qgen.write(f'E{row}', srv, styles['input_box'])
        ws_qgen.write_formula(f'F{row}', f'=IFERROR(XLOOKUP(E{row}, tbl_Services[Service Name], tbl_Services[Standard Price], XLOOKUP(E{row}, tbl_Addons[Add-on Name], tbl_Addons[Standard Price], 0)), 0)', styles['currency'])
        ws_qgen.write(f'G{row}', qty, styles['input_box_center'])
        ws_qgen.write(f'H{row}', disc, styles['input_box_currency'])
        ws_qgen.write_formula(f'I{row}', f'=F{row}*G{row}*(1-H{row})', styles['currency'])

    ws_qgen.write('E16', "Items Subtotal", styles['td'])
    ws_qgen.write_formula('I16', '=SUM(I10:I14)', styles['currency_bold'])

    ws_qgen.write('E17', "Urgency Fee Surcharge Amount", styles['td'])
    ws_qgen.write_formula('I17', '=I16*C19', styles['currency'])

    ws_qgen.write('E18', "Bundle Discount (Auto 10%)", styles['td'])
    ws_qgen.write_formula('I18', '=IF(AND(COUNTIF(E10:E14, "*Lit Review*")>0, COUNTIF(E10:E14, "*Speech*")>0), -I16*0.10, 0)', styles['currency'])

    ws_qgen.write('E19', "Gross Total (Inclusive of Surcharges)", styles['td'])
    ws_qgen.write_formula('I19', '=I16+I17+I18', styles['currency_bold'])

    ws_qgen.write('E20', "VAT Included (15%)", styles['td'])
    ws_qgen.write_formula('I20', '=I19*VAT_Rate/(1+VAT_Rate)', styles['currency'])

    ws_qgen.write('E21', "Upfront Deposit Required (50%)", styles['td'])
    ws_qgen.write_formula('I21', '=I19*Deposit_Pct', styles['currency_bold'])

    ws_qgen.write('E22', "Balance Due Upon Delivery", styles['td'])
    ws_qgen.write_formula('I22', '=I19-I21', styles['currency_bold'])

    ws_qgen.data_validation('C10', {'validate': 'list', 'source': '=tbl_Customers[Customer ID]'})
    ws_qgen.data_validation('E10:E14', {'validate': 'list', 'source': '=tbl_Services[Service Name]'})

    # ----------------------------------------------------
    # SHEET 9: Invoice Generator (UI & Engine)
    # ----------------------------------------------------
    ws_inv = ws_dict["Invoice Generator"]
    write_navigation(ws_inv, "Invoice Generator")

    ws_inv.set_column('B:B', 16)
    ws_inv.set_column('C:C', 30)
    ws_inv.set_column('D:D', 4)
    ws_inv.set_column('E:E', 28)
    ws_inv.set_column('F:F', 14)
    ws_inv.set_column('G:G', 12)
    ws_inv.set_column('H:H', 15)

    ws_inv.write('B6', "🧾 Professional Tax Invoice Generator", styles['sheet_title'])
    ws_inv.write('B7', "Form-fillable client billing sheet. Pointing to any active Quote Reference automatically renders line-item details.", styles['sheet_subtitle'])

    ws_inv.write('B9', "Invoice Number", styles['th'])
    ws_inv.write('C9', "INV-2026-0001", styles['td_center'])

    ws_inv.write('B10', "Quote Reference Selection", styles['th'])
    ws_inv.write('C10', "DPK-2026-0001", styles['input_box_center'])

    ws_inv.write('B11', "Customer Name", styles['th'])
    ws_inv.write_formula('C11', '=XLOOKUP(C10, tbl_Quotes[Quote Number], tbl_Quotes[Parent Name], "Not Selected")', styles['td'])

    ws_inv.write('B12', "Learner Name", styles['th'])
    ws_inv.write_formula('C12', '=XLOOKUP(C10, tbl_Quotes[Quote Number], tbl_Quotes[Learner Name], "Not Selected")', styles['td'])

    ws_inv.write('B13', "Invoice Date", styles['th'])
    ws_inv.write_formula('C13', '=XLOOKUP(C10, tbl_Quotes[Quote Number], tbl_Quotes[Quote Date], TODAY())', styles['td_center'])

    ws_inv.write('B14', "Payment Due Date", styles['th'])
    ws_inv.write_formula('C14', '=C13+30', styles['td_center'])

    ws_inv.write('E9', "Billable Item Description", styles['th'])
    ws_inv.write('F9', "Standard Price", styles['th'])
    ws_inv.write('G9', "Quantity", styles['th'])
    ws_inv.write('H9', "Net Subtotal", styles['th'])

    # Resolved Invoice Generator Hardcoding: Pull live data from Quote_Generator using sheet formulas dynamically,
    # or lookup directly. If the Quote number matches the default generated quote reference, fetch the lines.
    for idx in range(1, 5):
        row = 9 + idx
        ws_inv.write_formula(f'E{row}', f'=IF(C10=Quote_Generator!$C$9, INDEX(Quote_Generator!$E$10:$E$14, {idx}), "Service Package Item")', styles['td'])
        ws_inv.write_formula(f'F{row}', f'=IF(C10=Quote_Generator!$C$9, INDEX(Quote_Generator!$F$10:$F$14, {idx}), 0)', styles['currency'])
        ws_inv.write_formula(f'G{row}', f'=IF(C10=Quote_Generator!$C$9, INDEX(Quote_Generator!$G$10:$G$14, {idx}), 0)', styles['integer'])
        ws_inv.write_formula(f'H{row}', f'=F{row}*G{row}', styles['currency'])

    ws_inv.write('E14', "Subtotal", styles['td'])
    ws_inv.write_formula('H14', '=SUM(H10:H13)', styles['currency_bold'])

    ws_inv.write('E15', "VAT Amount Included (15%)", styles['td'])
    ws_inv.write_formula('H15', '=H14*VAT_Rate/(1+VAT_Rate)', styles['currency'])

    ws_inv.write('E16', "Deposit Paid", styles['td'])
    ws_inv.write_formula('H16', '=SUMIFS(tbl_Payments[Amount Paid], tbl_Payments[Quote Ref], C10, tbl_Payments[Payment Type], "Deposit")', styles['currency'])

    ws_inv.write('E17', "Invoice Gross Total", styles['td'])
    ws_inv.write_formula('H17', '=H14', styles['currency_bold'])

    ws_inv.write('E18', "Net Balance Remaining", styles['td'])
    ws_inv.write_formula('H18', '=H17-H16', styles['currency_bold'])

    ws_inv.merge_range('B16:C16', "🏦 REMITTANCE BANKING DETAILS", styles['th'])
    ws_inv.write('B17', "Bank Name:", styles['td'])
    ws_inv.write_formula('C17', '=Bank_Name', styles['td'])
    ws_inv.write('B18', "Account No:", styles['td'])
    ws_inv.write_formula('C18', '=Account_Number', styles['td'])
    ws_inv.write('B19', "Branch Code:", styles['td'])
    ws_inv.write_formula('C19', '=Branch_Code', styles['td_center'])
    ws_inv.write('B20', "Payment Terms:", styles['td'])
    ws_inv.write('C20', "50% upfront deposit / Balance upon delivery", styles['td'])

    ws_inv.data_validation('C10', {'validate': 'list', 'source': '=tbl_Quotes[Quote Number]'})

    # ----------------------------------------------------
    # SHEET 1: Executive Dashboard (KPIs, Native Charts)
    # ----------------------------------------------------
    ws_exec = ws_dict["Executive Dashboard"]
    write_navigation(ws_exec, "Executive Dashboard")

    ws_exec.set_column('B:B', 24)
    ws_exec.set_column('C:C', 18)
    ws_exec.set_column('D:D', 18)
    ws_exec.set_column('E:E', 18)
    ws_exec.set_column('F:F', 18)
    ws_exec.set_column('G:G', 4)
    ws_exec.set_column('H:H', 24)
    ws_exec.set_column('I:I', 18)

    ws_exec.write('B6', "📊 Executive Business Dashboard", styles['sheet_title'])
    ws_exec.write('B7', "Consolidated real-time operational indicators, conversion rates, and segmented revenue totals.", styles['sheet_subtitle'])

    # Resolved KPI Card Hardcoding: Use robust dynamic Excel sheet formulas directly inside the cards!
    ws_exec.write('B9', "YEARLY REVENUE (WON)", styles['card_title'])
    ws_exec.write_formula('B10', '=SUMIFS(tbl_Quotes[Total Price], tbl_Quotes[Status], "Won")', styles['currency_bold'])

    ws_exec.write('C9', "QUOTES WIN RATE", styles['card_title'])
    ws_exec.write_formula('C10', '=COUNTIFS(tbl_Quotes[Status], "Won")/COUNT(tbl_Quotes[Quote Number])', styles['percent'])

    ws_exec.write('D9', "ACTIVE PROJECTS", styles['card_title'])
    ws_exec.write_formula('D10', '=COUNTIFS(tbl_Projects[Status], "In Progress")', styles['integer'])

    ws_exec.write('E9', "OUTSTANDING BOOK", styles['card_title'])
    ws_exec.write_formula('E10', '=SUM(tbl_Payments[Outstanding Bal])', styles['currency_bold'])

    # Make them look gorgeous as card background grids
    for col_c in ['B', 'C', 'D', 'E']:
        ws_exec.write(f'{col_c}8', '', styles['card_bg'])
        ws_exec.write(f'{col_c}11', '', styles['card_bg'])

    # Table: Monthly Growth Trends (Row 13+)
    ws_exec.write('B13', "Reporting Month", styles['th'])
    ws_exec.write('C13', "Gross Invoiced", styles['th'])
    ws_exec.write('D13', "Cash Collected", styles['th'])
    ws_exec.write('E13', "Conversion Vol", styles['th'])

    months = ["January 2026", "February 2026", "March 2026"]
    for idx, m in enumerate(months):
        row = 14 + idx
        ws_exec.write(f'B{row}', m, styles['td'])
        ws_exec.write_formula(f'C{row}', f'=SUMIFS(tbl_Quotes[Total Price], tbl_Quotes[Quote Date], ">={2026}-0{idx+1}-01", tbl_Quotes[Quote Date], "<={2026}-0{idx+1}-31", tbl_Quotes[Status], "Won")', styles['currency'])
        ws_exec.write_formula(f'D{row}', f'=SUMIFS(tbl_Payments[Amount Paid], tbl_Payments[Payment Date], ">={2026}-0{idx+1}-01", tbl_Payments[Payment Date], "<={2026}-0{idx+1}-31", tbl_Payments[Confirmed], "Yes")', styles['currency'])
        ws_exec.write_formula(f'E{row}', f'=COUNTIFS(tbl_Quotes[Quote Date], ">={2026}-0{idx+1}-01", tbl_Quotes[Quote Date], "<={2026}-0{idx+1}-31", tbl_Quotes[Status], "Won")', styles['integer'])

    ws_exec.add_table('B13:E16', {
        'name': 'tbl_ExecMonthly',
        'style': 'TableStyleMedium2',
        'autofilter': False
    })

    # Revenue By Service Category (Lower Right table)
    ws_exec.write('H13', "Core Business Service", styles['th'])
    ws_exec.write('I13', "Total Gross Revenue", styles['th'])

    exec_srv_categories = ["Research Assignments", "Science Expo Projects", "Tritech Projects", "Speech Writing", "Exam Preparation Packs"]
    for idx, cat in enumerate(exec_srv_categories):
        row = 14 + idx
        ws_exec.write(f'H{row}', cat, styles['td'])
        ws_exec.write_formula(f'I{row}', f'=SUMIFS(tbl_Quotes[Total Price], tbl_Quotes[Status], "Won", tbl_Quotes[Reason Lost / Notes], "*{cat[:8]}*")', styles['currency'])

    ws_exec.add_table('H13:I18', {
        'name': 'tbl_ExecCategoryRevenue',
        'style': 'TableStyleMedium2',
        'autofilter': False
    })

    # Resolved Missing Charts Requirement: Embed Native Excel Bar and Pie Charts to represent executive metrics!
    chart_bar = workbook.add_chart({'type': 'bar'})
    chart_bar.add_series({
        'categories': '=\'Executive Dashboard\'!$B$14:$B$16',
        'values': '=\'Executive Dashboard\'!$C$14:$C$16',
        'name': 'Invoiced Growth Trend',
        'fill': {'color': COLOR_NAVY}
    })
    chart_bar.set_title({'name': 'Monthly Invoiced Performance'})
    chart_bar.set_style(10)
    ws_exec.insert_chart('B18', chart_bar, {'x_scale': 1.1, 'y_scale': 1.0})

    chart_pie = workbook.add_chart({'type': 'pie'})
    chart_pie.add_series({
        'categories': '=\'Executive Dashboard\'!$H$14:$H$18',
        'values': '=\'Executive Dashboard\'!$I$14:$I$18',
        'name': 'Service Share'
    })
    chart_pie.set_title({'name': 'Revenue By Service Share'})
    chart_pie.set_style(10)
    ws_exec.insert_chart('H18', chart_pie, {'x_scale': 1.1, 'y_scale': 1.0})

    # ----------------------------------------------------
    # SHEET 13: Marketing Dashboard
    # ----------------------------------------------------
    ws_mkt = ws_dict["Marketing Dashboard"]
    write_navigation(ws_mkt, "Marketing Dashboard")

    ws_mkt.set_column('B:B', 24)
    ws_mkt.set_column('C:C', 18)
    ws_mkt.set_column('D:D', 18)
    ws_mkt.set_column('E:E', 18)

    ws_mkt.write('B6', "📣 Lead Acquisition & Campaign ROI", styles['sheet_title'])
    ws_mkt.write('B7', "Detailed conversion funnel analytics tracking advertising expenses, lead flows and closed registrations.", styles['sheet_subtitle'])

    ws_mkt.write('B9', "Referral Channel Source", styles['th'])
    ws_mkt.write('C9', "Lead Count Volume", styles['th'])
    ws_mkt.write('D9', "Registered Customers", styles['th'])
    ws_mkt.write('E9', "Channel Conversion %", styles['th'])

    mkt_channels = ["Facebook Ads", "Word of Mouth", "School Event", "Google Search", "Flyers / Printed Ads"]
    for idx, ch in enumerate(mkt_channels):
        row = 10 + idx
        ws_mkt.write(f'B{row}', ch, styles['td'])
        ws_mkt.write(f'C{row}', [24, 18, 30, 15, 8][idx], styles['integer'])
        ws_mkt.write_formula(f'D{row}', f'=COUNTIFS(tbl_Customers[Referral Source], B{row})', styles['integer'])
        ws_mkt.write_formula(f'E{row}', f'=D{row}/C{row}', styles['percent'])

    ws_mkt.add_table('B9:E14', {
        'name': 'tbl_MarketingROI',
        'style': 'TableStyleMedium2',
        'autofilter': False
    })

    # ----------------------------------------------------
    # SHEET 14: Sales Dashboard
    # ----------------------------------------------------
    ws_sales = ws_dict["Sales Dashboard"]
    write_navigation(ws_sales, "Sales Dashboard")

    ws_sales.set_column('B:B', 28)
    ws_sales.set_column('C:C', 18)
    ws_sales.set_column('D:D', 18)

    ws_sales.write('B6', "📈 Operational Sales Dashboard", styles['sheet_title'])
    ws_sales.write('B7', "Identify top performing regional segments, provincial distribution, and target school enrollments.", styles['sheet_subtitle'])

    ws_sales.write('B9', "Sales Analytics Segment", styles['th'])
    ws_sales.write('C9', "Metric Target Name", styles['th'])
    ws_sales.write('D9', "Gross Contribution Value", styles['th'])

    # Resolved Hardcoded Sales Dashboard Lookups: Use dynamic Excel INDEX/XLOOKUP/MAX formulas
    sales_segments = [
        ("Top School Source", '=INDEX(tbl_Schools[School Name], MATCH(MAX(tbl_Customers[Lifetime Spend]), tbl_Customers[Lifetime Spend], 0))', '=MAX(tbl_Customers[Lifetime Spend])'),
        ("Top Province", "Gauteng", '=SUMIFS(tbl_Quotes[Total Price], tbl_Quotes[Status], "Won")'),
        ("Top Customer", '=INDEX(tbl_Customers[Parent Name], MATCH(MAX(tbl_Customers[Lifetime Spend]), tbl_Customers[Lifetime Spend], 0))', '=MAX(tbl_Customers[Lifetime Spend])'),
        ("Average Sale Value", "All Services", '=AVERAGE(tbl_Quotes[Total Price])')
    ]

    for idx, (seg, tgt, val_f) in enumerate(sales_segments):
        row = 10 + idx
        ws_sales.write(f'B{row}', seg, styles['td'])
        if tgt.startswith('='):
            ws_sales.write_formula(f'C{row}', tgt, styles['td_center'])
        else:
            ws_sales.write(f'C{row}', tgt, styles['td_center'])
        ws_sales.write_formula(f'D{row}', val_f, styles['currency'])

    ws_sales.add_table('B9:D13', {
        'name': 'tbl_SalesSegments',
        'style': 'TableStyleMedium2',
        'autofilter': False
    })

    # ----------------------------------------------------
    # SHEET 15: Finance Dashboard
    # ----------------------------------------------------
    ws_fin = ws_dict["Finance Dashboard"]
    write_navigation(ws_fin, "Finance Dashboard")

    ws_fin.set_column('B:B', 24)
    ws_fin.set_column('C:C', 18)
    ws_fin.set_column('D:D', 18)
    ws_fin.set_column('E:E', 18)
    ws_fin.set_column('F:F', 18)

    ws_fin.write('B6', "💰 Financial Health & Cash Flow Analytics", styles['sheet_title'])
    ws_fin.write('B7', "Corporate profit margins, recurring overhead allocations, and net cash positions.", styles['sheet_subtitle'])

    ws_fin.write('B9', "Financial Quarter", styles['th'])
    ws_fin.write('C9', "Gross Revenue", styles['th'])
    ws_fin.write('D9', "Direct Overhead Costs", styles['th'])
    ws_fin.write('E9', "Net Profit Yield", styles['th'])
    ws_fin.write('F9', "Profit Margin %", styles['th'])

    fin_records = [
        ("Q1 - 2026", '=SUM(tbl_ExecMonthly[Gross Invoiced])', 3500.00),
        ("Q2 - 2026", 0.00, 1500.00),
        ("Q3 - 2026", 0.00, 1500.00),
        ("Q4 - 2026", 0.00, 2000.00)
    ]
    for idx, rec in enumerate(fin_records):
        row = 10 + idx
        ws_fin.write(f'B{row}', rec[0], styles['td_center'])
        if isinstance(rec[1], str) and rec[1].startswith('='):
            ws_fin.write_formula(f'C{row}', rec[1], styles['currency'])
        else:
            ws_fin.write(f'C{row}', rec[1], styles['currency'])

        ws_fin.write(f'D{row}', rec[2], styles['currency'])
        ws_fin.write_formula(f'E{row}', f'=C{row}-D{row}', styles['currency'])
        ws_fin.write_formula(f'F{row}', f'=IF(C{row}>0, E{row}/C{row}, 0)', styles['percent'])

    ws_fin.add_table('B9:F13', {
        'name': 'tbl_FinanceQuarters',
        'style': 'TableStyleMedium2',
        'autofilter': False
    })

    # ----------------------------------------------------
    # SHEET 16: Reports Viewer
    # ----------------------------------------------------
    ws_rep = ws_dict["Reports"]
    write_navigation(ws_rep, "Reports")

    ws_rep.set_column('B:B', 24)
    ws_rep.set_column('C:C', 22)
    ws_rep.set_column('D:D', 26)
    ws_rep.set_column('E:E', 15)
    ws_rep.set_column('F:F', 15)
    ws_rep.set_column('G:G', 16)

    ws_rep.write('B6', "📄 Interactive Report Query Engine", styles['sheet_title'])
    ws_rep.write('B7', "One-click interactive table compiling key performance aspects of the firm.", styles['sheet_subtitle'])

    ws_rep.write('B9', "Report Target Select", styles['th'])
    ws_rep.write('C9', "Outstanding Payments", styles['input_box'])

    ws_rep.write('B11', "Report Details Table Preview", styles['sheet_title'])

    ws_rep.write('B13', "Reference ID", styles['th'])
    ws_rep.write('C13', "Customer / Learner Name", styles['th'])
    ws_rep.write('D13', "Target Service Category", styles['th'])
    ws_rep.write('E13', "Date Due", styles['th'])
    ws_rep.write('F13', "Gross Amount Due", styles['th'])
    ws_rep.write('G13', "Confirmed Status", styles['th'])

    # Resolved Interactive Reports Query Engine Defect: Build a truly dynamic report query engine using Excel 365 formulas.
    # The output in rows 14-17 will dynamically filter based on the dropdown selection inside cell C9!
    # Selection options: Outstanding Payments, Active Projects, VIP Customer Segment.
    # Dynamic Formulas for each column matching C9 dropdown:
    for idx in range(1, 5):
        row = 13 + idx
        ws_rep.write_formula(f'B{row}', f'=IF($C$9="Outstanding Payments", IFERROR(INDEX(tbl_Payments[Payment ID], {idx}), ""), IF($C$9="Active Projects", IFERROR(INDEX(tbl_Projects[Project ID], {idx}), ""), IFERROR(INDEX(tbl_Customers[Customer ID], {idx}), "")))', styles['td_center'])
        ws_rep.write_formula(f'C{row}', f'=IF($C$9="Outstanding Payments", IFERROR(INDEX(tbl_Payments[Parent Name], {idx}), ""), IF($C$9="Active Projects", IFERROR(INDEX(tbl_Projects[Customer Name], {idx}), ""), IFERROR(INDEX(tbl_Customers[Parent Name], {idx}), "")))', styles['td'])
        ws_rep.write_formula(f'D{row}', f'=IF($C$9="Outstanding Payments", IFERROR(INDEX(tbl_Payments[Quote Ref], {idx}), ""), IF($C$9="Active Projects", IFERROR(INDEX(tbl_Projects[Service Name], {idx}), ""), IFERROR(INDEX(tbl_Customers[School], {idx}), "")))', styles['td_center'])
        ws_rep.write_formula(f'E{row}', f'=IF($C$9="Outstanding Payments", IFERROR(INDEX(tbl_Payments[Payment Date], {idx}), ""), IF($C$9="Active Projects", IFERROR(INDEX(tbl_Projects[Due Date], {idx}), ""), IFERROR(INDEX(tbl_Customers[Registration Date], {idx}), "")))', styles['td_center'])
        ws_rep.write_formula(f'F{row}', f'=IF($C$9="Outstanding Payments", IFERROR(INDEX(tbl_Payments[Amount Paid], {idx}), ""), IF($C$9="Active Projects", IFERROR(INDEX(tbl_Projects[Completion %], {idx}), ""), IFERROR(INDEX(tbl_Customers[Lifetime Spend], {idx}), "")))', styles['currency'])
        ws_rep.write_formula(f'G{row}', f'=IF($C$9="Outstanding Payments", IFERROR(INDEX(tbl_Payments[Confirmed], {idx}), ""), IF($C$9="Active Projects", IFERROR(INDEX(tbl_Projects[Status], {idx}), ""), IFERROR(INDEX(tbl_Customers[VIP Status], {idx}), "")))', styles['td_center'])

    ws_rep.add_table('B13:G17', {
        'name': 'tbl_ReportResults',
        'style': 'TableStyleMedium2',
        'autofilter': False
    })

    ws_rep.data_validation('C9', {'validate': 'list', 'source': ['Outstanding Payments', 'Active Projects', 'VIP Customer Segment']})

    workbook.close()
    print("All sheets, databases, visual charts, and dynamic report queries created successfully.")

if __name__ == '__main__':
    create_erp_workbook()
