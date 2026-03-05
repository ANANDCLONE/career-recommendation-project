"""
CareerPath Pro - SQLite Database Setup
Run this once to create tables and seed data.
"""
import sqlite3
import os
import json

DB_PATH = os.path.join(os.path.dirname(__file__), 'careerpath.db')


def setup():
    print(f"[DB] Setting up SQLite database at: {DB_PATH}")
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys=ON")
    c = conn.cursor()

    # ── USERS ───────────────────────────────────────────────
    c.execute('''CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE,
        password_hash TEXT NOT NULL,
        stream TEXT CHECK(stream IN ('Science','Commerce','Arts')) DEFAULT NULL,
        year TEXT CHECK(year IN ('11th','12th','Graduate')) DEFAULT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )''')

    # ── APTITUDE QUESTIONS ──────────────────────────────────
    c.execute('''CREATE TABLE IF NOT EXISTS aptitude_questions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        stream TEXT NOT NULL,
        year TEXT NOT NULL,
        question TEXT NOT NULL,
        option_a TEXT NOT NULL,
        option_b TEXT NOT NULL,
        option_c TEXT NOT NULL,
        option_d TEXT NOT NULL,
        correct_option TEXT NOT NULL,
        category TEXT NOT NULL,
        difficulty TEXT DEFAULT 'Medium'
    )''')

    # ── TEST RESULTS ─────────────────────────────────────────
    c.execute('''CREATE TABLE IF NOT EXISTS test_results (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        total_score INTEGER NOT NULL,
        max_score INTEGER NOT NULL,
        percentage REAL NOT NULL,
        category_scores TEXT,
        taken_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
    )''')

    # ── CAREERS ──────────────────────────────────────────────
    c.execute('''CREATE TABLE IF NOT EXISTS careers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        stream TEXT NOT NULL,
        description TEXT,
        avg_salary TEXT,
        growth_rate TEXT,
        required_skills TEXT,
        icon TEXT DEFAULT 'briefcase'
    )''')

    # ── SKILLS ───────────────────────────────────────────────
    c.execute('''CREATE TABLE IF NOT EXISTS skills (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        category TEXT NOT NULL,
        description TEXT
    )''')

    # ── USER SELECTED CAREERS ─────────────────────────────────
    c.execute('''CREATE TABLE IF NOT EXISTS user_careers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        career_id INTEGER NOT NULL,
        selected_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
        FOREIGN KEY (career_id) REFERENCES careers(id) ON DELETE CASCADE,
        UNIQUE(user_id, career_id)
    )''')

    # ── SKILL RESOURCES ───────────────────────────────────────
    c.execute('''CREATE TABLE IF NOT EXISTS skill_resources (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        skill_id INTEGER NOT NULL,
        title TEXT NOT NULL,
        resource_type TEXT NOT NULL,
        url TEXT,
        platform TEXT,
        duration TEXT,
        is_free INTEGER DEFAULT 1,
        FOREIGN KEY (skill_id) REFERENCES skills(id) ON DELETE CASCADE
    )''')

    # ── RECOMMENDATIONS ───────────────────────────────────────
    c.execute('''CREATE TABLE IF NOT EXISTS recommendations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        career_id INTEGER NOT NULL,
        match_score REAL NOT NULL,
        generated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
        FOREIGN KEY (career_id) REFERENCES careers(id) ON DELETE CASCADE
    )''')

    print("[OK] Tables created.")

    # ── SEED: APTITUDE QUESTIONS ──────────────────────────────
    existing = c.execute("SELECT COUNT(*) FROM aptitude_questions").fetchone()[0]
    if existing == 0:
        questions = [
            # Science 11th
            ('Science','11th','What is the SI unit of force?','Joule','Newton','Pascal','Watt','B','Physics','Easy'),
            ('Science','11th','Which gas is most abundant in Earth\'s atmosphere?','Oxygen','Carbon Dioxide','Nitrogen','Argon','C','Chemistry','Easy'),
            ('Science','11th','What is the value of acceleration due to gravity (approx)?','8.9 m/s²','9.8 m/s²','10.8 m/s²','11.2 m/s²','B','Physics','Easy'),
            ('Science','11th','DNA stands for?','Deoxyribonucleic Acid','Diribonucleic Acid','Deoxyribose Nucleic Acid','None of the above','A','Biology','Easy'),
            ('Science','11th','If f(x) = x² + 3x + 2, what is f(2)?','10','12','8','6','B','Mathematics','Medium'),
            ('Science','11th','Which of these is a vector quantity?','Speed','Mass','Temperature','Velocity','D','Physics','Medium'),
            ('Science','11th','The pH of pure water is?','5','6','7','8','C','Chemistry','Easy'),
            ('Science','11th','What is the powerhouse of the cell?','Nucleus','Mitochondria','Ribosome','Golgi Body','B','Biology','Easy'),
            ('Science','11th','Solve: If 2x + 5 = 15, find x','4','5','6','7','B','Mathematics','Easy'),
            ('Science','11th','Which element has atomic number 6?','Nitrogen','Oxygen','Carbon','Boron','C','Chemistry','Easy'),
            # Science 12th
            ('Science','12th','What is the formula for Ohm\'s Law?','V = IR','V = I/R','I = VR','R = VI','A','Physics','Easy'),
            ('Science','12th','Which programming paradigm does Python primarily support?','Procedural only','Object-Oriented only','Multi-paradigm','Functional only','C','Computer Science','Medium'),
            ('Science','12th','What is the derivative of sin(x)?','-cos(x)','cos(x)','-sin(x)','tan(x)','B','Mathematics','Medium'),
            ('Science','12th','Mendel\'s law of segregation applies to?','RNA','Alleles','Proteins','Chromosomes','B','Biology','Medium'),
            ('Science','12th','The speed of light in vacuum is approximately?','2×10⁸ m/s','3×10⁸ m/s','4×10⁸ m/s','3×10⁶ m/s','B','Physics','Easy'),
            ('Science','12th','What does NaOH represent?','Sodium Hydroxide','Sodium Hypochlorite','Nickel Oxide','Nitrogen Hydroxide','A','Chemistry','Easy'),
            ('Science','12th','If a matrix A is 3×4 and B is 4×2, the product AB is of order?','3×2','4×4','2×3','3×4','A','Mathematics','Medium'),
            ('Science','12th','What is Binary Search time complexity?','O(n)','O(n²)','O(log n)','O(1)','C','Computer Science','Hard'),
            ('Science','12th','What hormone regulates blood sugar?','Adrenaline','Insulin','Thyroxine','Glucagon','B','Biology','Medium'),
            ('Science','12th','E=mc² was given by?','Newton','Bohr','Einstein','Faraday','C','Physics','Easy'),
            # Commerce 11th
            ('Commerce','11th','What is GDP?','General Domestic Product','Gross Domestic Product','Government Domestic Policy','Gross Data Product','B','Economics','Easy'),
            ('Commerce','11th','Double-entry bookkeeping means?','Writing entries twice','Every debit has an equal credit','Two people record entries','Two ledgers maintained','B','Accountancy','Medium'),
            ('Commerce','11th','What is the full form of GST?','Goods and Services Tax','General Sales Tax','Government Service Tax','Gross Sales Tax','A','Business Studies','Easy'),
            ('Commerce','11th','Which market structure has only one seller?','Oligopoly','Monopoly','Duopoly','Perfect Competition','B','Economics','Easy'),
            ('Commerce','11th','A balance sheet shows?','Profits and Losses','Assets, Liabilities and Equity','Cash Flow only','Revenue only','B','Accountancy','Medium'),
            ('Commerce','11th','What does ROI stand for?','Return on Investment','Rate of Inflation','Risk of Insolvency','Revenue Over Income','A','Business Studies','Easy'),
            ('Commerce','11th','Law of demand states: as price increases, demand?','Increases','Decreases','Stays same','Doubles','B','Economics','Easy'),
            ('Commerce','11th','If cost price = ₹500 and profit = 20%, selling price is?','₹550','₹580','₹600','₹620','C','Mathematics','Medium'),
            ('Commerce','11th','A cheque is a?','Currency Note','Negotiable Instrument','Bond','Debenture','B','Business Studies','Medium'),
            ('Commerce','11th','Depreciation is charged on?','Current Assets','Fixed Assets','Liabilities','Capital','B','Accountancy','Easy'),
            # Arts 11th
            ('Arts','11th','Which period is known as the Renaissance?','10th-11th century','14th-17th century','18th-19th century','20th century','B','History','Medium'),
            ('Arts','11th','Who wrote "Pride and Prejudice"?','Emily Brontë','Jane Austen','Virginia Woolf','George Eliot','B','Literature','Easy'),
            ('Arts','11th','Preamble of the Indian Constitution begins with?','We the Citizens','We the People of India','In the name of God','Justice for All','B','Political Science','Easy'),
            ('Arts','11th','Sigmund Freud is associated with?','Behaviourism','Psychoanalysis','Humanism','Cognitivism','B','Psychology','Medium'),
            ('Arts','11th','The Yellow River flows through?','India','Japan','China','Korea','C','Geography','Easy'),
            ('Arts','11th','Keynesian economics focuses on?','Free markets','Government intervention','Monetary policy only','Laissez-faire','B','Sociology/Economics','Hard'),
            ('Arts','11th','The study of languages is called?','Ethnology','Anthropology','Linguistics','Philology','C','Literature','Medium'),
            ('Arts','11th','Who painted the Mona Lisa?','Michelangelo','Raphael','Leonardo da Vinci','Donatello','C','Fine Arts','Easy'),
            ('Arts','11th','Which is the largest democracy in the world?','USA','UK','India','Brazil','C','Political Science','Easy'),
            ('Arts','11th','Maslow\'s hierarchy of needs top level is?','Safety','Love and Belonging','Esteem','Self-Actualization','D','Psychology','Medium'),

            # Commerce 12th
            ('Commerce','12th','Which financial statement shows cash inflows and outflows?','Balance Sheet','Income Statement','Cash Flow Statement','Trial Balance','C','Accountancy','Medium'),
            ('Commerce','12th','What is the primary goal of financial management?','Maximizing Revenue','Minimizing Costs','Maximizing Shareholder Wealth','Increasing Market Share','C','Business Studies','Medium'),
            ('Commerce','12th','SENSEX is related to?','NSE','BSE','RBI','SEBI','B','Economics','Easy'),
            ('Commerce','12th','A bill of exchange is drawn by?','Drawee','Drawer','Payee','Bearer','B','Accountancy','Medium'),
            ('Commerce','12th','Which of the following is NOT a function of RBI?','Issuing currency','Banker to government','Managing forex reserves','Granting business loans to individuals','D','Economics','Hard'),
            ('Commerce','12th','The term "Blue Chip" refers to?','High-risk stocks','Shares of well-established companies','Government bonds','Mutual funds','B','Business Studies','Medium'),
            ('Commerce','12th','Contribution = ?','Sales - Fixed Costs','Sales - Variable Costs','Profit + Fixed Costs','Revenue - Tax','B','Accountancy','Hard'),
            ('Commerce','12th','Which act governs companies in India?','Companies Act 2013','FEMA 1999','SEBI Act 1992','Income Tax Act 1961','A','Business Studies','Easy'),
            ('Commerce','12th','If fixed costs = ₹50,000 and contribution per unit = ₹25, BEP (units) is?','1500','2000','2500','3000','B','Accountancy','Hard'),
            ('Commerce','12th','Inelastic demand means?','Demand changes greatly with price','Demand barely changes with price','Supply is fixed','Price is constant','B','Economics','Medium'),

            # Commerce Graduate
            ('Commerce','Graduate','NPV stands for?','Net Present Value','Net Profit Value','Nominal Price Value','Net Performance Value','A','Finance','Easy'),
            ('Commerce','Graduate','A debenture holder is a?','Owner of the company','Creditor of the company','Partner of the company','Shareholder','B','Finance','Medium'),
            ('Commerce','Graduate','Working capital = ?','Fixed Assets - Current Liabilities','Current Assets - Current Liabilities','Total Assets - Total Liabilities','Revenue - Expenses','B','Accountancy','Medium'),
            ('Commerce','Graduate','IFRS stands for?','International Finance Reporting Standards','International Financial Reporting Standards','Indian Financial Reporting System','International Fiscal Regulation Standards','B','Accountancy','Easy'),
            ('Commerce','Graduate','Which pricing strategy sets a low initial price to capture market share?','Skimming','Premium','Penetration','Value-based','C','Business Studies','Medium'),
            ('Commerce','Graduate','Porter\'s Five Forces does NOT include?','Threat of new entrants','Bargaining power of suppliers','Internal employee satisfaction','Threat of substitutes','C','Business Studies','Medium'),
            ('Commerce','Graduate','What is the Laffer Curve related to?','Trade policy','Tax rates and tax revenue','Inflation and unemployment','Supply and demand','B','Economics','Hard'),
            ('Commerce','Graduate','In a monopolistic competition market, firms compete on?','Price only','Output only','Product differentiation','Government subsidies','C','Economics','Medium'),
            ('Commerce','Graduate','Beta in finance measures?','Profitability','Liquidity','Market risk relative to the market','Interest rate risk','C','Finance','Hard'),
            ('Commerce','Graduate','Double taxation refers to?','Tax on imports and exports','Taxation of income at both corporate and shareholder levels','Two-time filing of tax returns','Tax in two countries','B','Finance','Medium'),

            # Arts 12th
            ('Arts','12th','The Universal Declaration of Human Rights was adopted in?','1945','1948','1950','1952','B','Political Science','Easy'),
            ('Arts','12th','Who is known as the "Father of Sociology"?','Karl Marx','Max Weber','Auguste Comte','Émile Durkheim','C','Sociology','Medium'),
            ('Arts','12th','The term "Laissez-faire" is associated with?','Government control','Free market economics','Communist theory','Social welfare','B','Economics','Medium'),
            ('Arts','12th','Cognitive Dissonance theory was proposed by?','Sigmund Freud','Leon Festinger','Carl Rogers','Abraham Maslow','B','Psychology','Hard'),
            ('Arts','12th','The Partition of Bengal took place in?','1901','1905','1911','1919','B','History','Easy'),
            ('Arts','12th','Which amendment of the Indian Constitution is known as the "Mini Constitution"?','42nd','44th','52nd','61st','A','Political Science','Hard'),
            ('Arts','12th','In literature, "stream of consciousness" is a technique used to?','Describe nature','Present a character\'s continuous thoughts','Narrate historical events','Show dialogue','B','Literature','Hard'),
            ('Arts','12th','The Bretton Woods Agreement established?','WTO','United Nations','IMF and World Bank','OPEC','C','Economics','Medium'),
            ('Arts','12th','What does anthropology primarily study?','Animal behavior','Ancient artifacts only','Human societies and cultures','Political systems','C','Sociology','Easy'),
            ('Arts','12th','Surrealism as an art movement emerged in which decade?','1900s','1920s','1940s','1960s','B','Fine Arts','Medium'),

            # Arts Graduate
            ('Arts','Graduate','Habeas Corpus is a writ that?','Demands explanation for detention','Transfers a case to higher court','Stops a lower court proceeding','Enforces a public duty','A','Political Science','Medium'),
            ('Arts','Graduate','The Feminist theory in sociology primarily focuses on?','Class conflict','Power relations and gender inequality','Structural functionalism','Rational choice','B','Sociology','Medium'),
            ('Arts','Graduate','Postmodernism in literature rejects?','Experimental writing','Grand narratives and absolute truth','Use of irony','Intertextuality','B','Literature','Hard'),
            ('Arts','Graduate','GDP Deflator is used to measure?','Real GDP from nominal GDP','Trade deficit','Government spending','Employment levels','A','Economics','Hard'),
            ('Arts','Graduate','The concept of "Panopticon" was given by?','Michel Foucault','Jacques Derrida','Jean Baudrillard','Jeremy Bentham','D','Sociology','Hard'),
            ('Arts','Graduate','Which Nobel Prize winning economist wrote "The General Theory of Employment"?','Milton Friedman','John Maynard Keynes','Paul Samuelson','Amartya Sen','B','Economics','Medium'),
            ('Arts','Graduate','Ethnography as a research method involves?','Statistical surveys','Controlled experiments','Immersive fieldwork and observation','Content analysis only','C','Sociology','Medium'),
            ('Arts','Graduate','The Truman Doctrine (1947) was aimed at?','Rebuilding Europe economically','Containing the spread of communism','Establishing the UN','Ending colonialism','B','History','Medium'),
            ('Arts','Graduate','Which psychological theory emphasizes free will and personal growth?','Behaviourism','Psychoanalysis','Humanistic Psychology','Cognitive Psychology','C','Psychology','Medium'),
            ('Arts','Graduate','Semantic differential scale is used in?','Economic forecasting','Measuring attitudes and meanings','Clinical blood tests','Literary criticism','B','Psychology','Hard'),

            # Science Graduate
            ('Science','Graduate','Which data structure uses LIFO principle?','Queue','Stack','Linked List','Tree','B','Computer Science','Easy'),
            ('Science','Graduate','What is Avogadro\'s number?','6.022 × 10²³','6.022 × 10²²','3.14 × 10²³','1.6 × 10⁻¹⁹','A','Chemistry','Easy'),
            ('Science','Graduate','Maxwell\'s equations describe?','Quantum mechanics','Gravitational field','Electromagnetic fields','Thermodynamic laws','C','Physics','Medium'),
            ('Science','Graduate','CRISPR-Cas9 is a technology used for?','Drug delivery','Gene editing','Protein synthesis','Cell imaging','B','Biology','Medium'),
            ('Science','Graduate','The P vs NP problem is from which field?','Physics','Mathematics','Computer Science','Chemistry','C','Computer Science','Hard'),
            ('Science','Graduate','Heisenberg Uncertainty Principle states that?','Energy is always conserved','Position and momentum cannot both be precisely known simultaneously','Light is both a wave and a particle','Entropy always increases','B','Physics','Hard'),
            ('Science','Graduate','Which sorting algorithm has the best average-case time complexity?','Bubble Sort','Selection Sort','Merge Sort','Insertion Sort','C','Computer Science','Medium'),
            ('Science','Graduate','DNA replication is described as?','Conservative','Semi-conservative','Dispersive','Random','B','Biology','Medium'),
            ('Science','Graduate','The Gibbs Free Energy equation is ΔG = ?','ΔH + TΔS','ΔH - TΔS','ΔS - TΔH','ΔH × TΔS','B','Chemistry','Hard'),
            ('Science','Graduate','A neural network is inspired by?','Computer circuits','The structure of human brain neurons','Database schemas','Mathematical sets','B','Computer Science','Medium'),
        ]
        c.executemany(
            '''INSERT INTO aptitude_questions
               (stream,year,question,option_a,option_b,option_c,option_d,correct_option,category,difficulty)
               VALUES (?,?,?,?,?,?,?,?,?,?)''', questions
        )
        print(f"[OK] Seeded {len(questions)} aptitude questions.")

    # ── SEED: CAREERS ─────────────────────────────────────────
    existing = c.execute("SELECT COUNT(*) FROM careers").fetchone()[0]
    if existing == 0:
        careers = [
            ('Software Engineer','Science','Design, develop and maintain software systems and applications','₹8-25 LPA','Very High (25%+)','["Programming","Data Structures","Algorithms","Problem Solving","Communication"]','code'),
            ('Data Scientist','Science','Analyze complex data to help organizations make better decisions','₹10-30 LPA','High (20%+)','["Statistics","Machine Learning","Python","SQL","Data Visualization"]','chart-bar'),
            ('Medical Doctor','Science','Diagnose and treat patients, promote health and prevent disease','₹8-50 LPA','Moderate (12%)','["Biology","Chemistry","Communication","Problem Solving","Empathy"]','heart'),
            ('Mechanical Engineer','Science','Design, develop and test mechanical systems and devices','₹5-20 LPA','Moderate (10%)','["Physics","Mathematics","CAD","Problem Solving","Technical Drawing"]','cog'),
            ('Biotechnologist','Science','Apply biological principles and technology to develop new products','₹5-18 LPA','High (15%+)','["Biology","Chemistry","Research","Lab Skills","Data Analysis"]','flask'),
            ('Chartered Accountant','Commerce','Provide financial advice, audit accounts and manage taxation','₹8-40 LPA','Stable (8%)','["Accountancy","Taxation","Finance","Analytical Thinking","Attention to Detail"]','calculator'),
            ('Investment Banker','Commerce','Help companies raise capital and advise on mergers and acquisitions','₹15-60 LPA','High (15%)','["Finance","Economics","Valuation","Communication","Negotiation"]','trending-up'),
            ('Marketing Manager','Commerce','Develop and implement marketing strategies to promote products','₹6-25 LPA','High (12%)','["Marketing","Communication","Creativity","Data Analysis","Leadership"]','bullhorn'),
            ('Business Analyst','Commerce','Analyze business processes and recommend improvements','₹6-20 LPA','Very High (25%)','["Analytics","Business Acumen","SQL","Communication","Problem Solving"]','briefcase'),
            ('HR Manager','Commerce','Oversee recruitment, training and employee relations','₹5-18 LPA','Moderate (10%)','["Communication","Leadership","Psychology","Organization","Conflict Resolution"]','users'),
            ('UX/UI Designer','Arts','Design user-friendly interfaces and experiences for digital products','₹6-22 LPA','Very High (22%)','["Design Thinking","Creativity","User Research","Figma","Communication"]','palette'),
            ('Journalist','Arts','Research, write and report news stories for various media','₹3-15 LPA','Changing (5%)','["Writing","Research","Communication","Critical Thinking","Networking"]','newspaper'),
            ('Lawyer','Any','Represent clients in legal matters and provide legal advice','₹5-40 LPA','Stable (9%)','["Logical Reasoning","Communication","Research","Negotiation","Ethics"]','scale'),
            ('Psychologist','Arts','Study human behavior and help people manage psychological issues','₹4-20 LPA','High (14%)','["Empathy","Communication","Research","Ethics","Problem Solving"]','brain'),
            ('Content Creator','Any','Create engaging content for digital platforms and media','₹3-20 LPA','Very High (30%)','["Creativity","Communication","Video Editing","Social Media","Storytelling"]','video'),
        ]
        c.executemany(
            'INSERT INTO careers (name,stream,description,avg_salary,growth_rate,required_skills,icon) VALUES (?,?,?,?,?,?,?)',
            careers
        )
        print(f"[OK] Seeded {len(careers)} careers.")

    # ── SEED: SKILLS ──────────────────────────────────────────
    existing = c.execute("SELECT COUNT(*) FROM skills").fetchone()[0]
    if existing == 0:
        skills = [
            ('Python Programming','Technical','Writing code in Python for data analysis, web development, and automation'),
            ('Data Structures & Algorithms','Technical','Understanding of arrays, trees, graphs, sorting, and searching'),
            ('SQL & Databases','Technical','Querying and managing relational databases'),
            ('Machine Learning','Technical','Building predictive models using ML algorithms'),
            ('Statistics & Probability','Analytical','Mathematical foundation for data analysis'),
            ('Financial Analysis','Analytical','Analyzing financial statements and metrics'),
            ('Digital Marketing','Business','SEO, social media, content, and paid advertising'),
            ('Communication Skills','Soft Skills','Written and verbal communication for professional settings'),
            ('Leadership','Soft Skills','Leading teams and managing projects effectively'),
            ('Creative Thinking','Soft Skills','Generating innovative ideas and solutions'),
            ('UI/UX Design','Creative','Designing user interfaces and experiences'),
            ('Video Editing','Creative','Editing videos for various digital platforms'),
            ('Research & Analysis','Analytical','Systematic investigation and data interpretation'),
            ('Public Speaking','Soft Skills','Presenting ideas confidently to an audience'),
            ('Legal Writing','Technical','Writing legal documents, contracts, and briefs'),
        ]
        c.executemany('INSERT INTO skills (name,category,description) VALUES (?,?,?)', skills)
        print(f"[OK] Seeded {len(skills)} skills.")

    # ── SEED: SKILL RESOURCES ─────────────────────────────────
    existing = c.execute("SELECT COUNT(*) FROM skill_resources").fetchone()[0]
    if existing == 0:
        resources = [
            (1,'Python for Everybody - Full Course','Course','https://www.coursera.org/specializations/python','Coursera','2 months',0),
            (1,'Python Tutorial - W3Schools','Article','https://www.w3schools.com/python/','W3Schools','Self-paced',1),
            (1,'Automate the Boring Stuff with Python','Book','https://automatetheboringstuff.com/','Online Book','Self-paced',1),
            (2,'Data Structures Easy to Advanced - Full Course','Video','https://www.youtube.com/watch?v=RBSGKlAvoiM','YouTube','8 hours',1),
            (2,'LeetCode Practice Problems','Practice','https://leetcode.com/','LeetCode','Ongoing',1),
            (3,'SQL Tutorial for Beginners','Video','https://www.youtube.com/watch?v=HXV3zeQKqGY','YouTube','4 hours',1),
            (3,'Mode SQL Tutorial','Course','https://mode.com/sql-tutorial/','Mode Analytics','3 hours',1),
            (4,'Machine Learning Specialization','Course','https://www.coursera.org/specializations/machine-learning-introduction','Coursera','3 months',0),
            (5,'Khan Academy Statistics','Course','https://www.khanacademy.org/math/statistics-probability','Khan Academy','Self-paced',1),
            (6,'Financial Analysis & Valuation','Course','https://www.edx.org/course/financial-analysis','edX','6 weeks',0),
            (7,'Google Digital Marketing Course','Course','https://learndigital.withgoogle.com/','Google','40 hours',1),
            (8,'Communication Skills - LinkedIn Learning','Course','https://www.linkedin.com/learning/','LinkedIn','2 hours',0),
            (10,'IDEO Design Thinking','Article','https://designthinking.ideo.com/','IDEO','Self-paced',1),
            (11,'Figma Tutorial for Beginners','Video','https://www.youtube.com/watch?v=FTFaQWZBqQ8','YouTube','2 hours',1),
            (12,'DaVinci Resolve Full Tutorial','Video','https://www.youtube.com/watch?v=63Ln33O4p4c','YouTube','3 hours',1),
        ]
        c.executemany(
            'INSERT INTO skill_resources (skill_id,title,resource_type,url,platform,duration,is_free) VALUES (?,?,?,?,?,?,?)',
            resources
        )
        print(f"[OK] Seeded {len(resources)} skill resources.")

    conn.commit()
    conn.close()
    print("\n[DONE] Database setup complete! careerpath.db is ready.")


if __name__ == '__main__':
    setup()
