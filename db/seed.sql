-- CareerPath Pro - Seed Data
USE careerpath_db;

-- =============================================
-- APTITUDE QUESTIONS - SCIENCE STREAM
-- =============================================
INSERT INTO aptitude_questions (stream, year, question, option_a, option_b, option_c, option_d, correct_option, category, difficulty) VALUES
-- Science 11th
('Science', '11th', 'What is the SI unit of force?', 'Joule', 'Newton', 'Pascal', 'Watt', 'B', 'Physics', 'Easy'),
('Science', '11th', 'Which gas is most abundant in Earth''s atmosphere?', 'Oxygen', 'Carbon Dioxide', 'Nitrogen', 'Argon', 'C', 'Chemistry', 'Easy'),
('Science', '11th', 'What is the value of acceleration due to gravity (approx)?', '8.9 m/s²', '9.8 m/s²', '10.8 m/s²', '11.2 m/s²', 'B', 'Physics', 'Easy'),
('Science', '11th', 'DNA stands for?', 'Deoxyribonucleic Acid', 'Diribonucleic Acid', 'Deoxyribose Nucleic Acid', 'None of the above', 'A', 'Biology', 'Easy'),
('Science', '11th', 'If f(x) = x² + 3x + 2, what is f(2)?', '10', '12', '8', '6', 'B', 'Mathematics', 'Medium'),
('Science', '11th', 'Which of these is a vector quantity?', 'Speed', 'Mass', 'Temperature', 'Velocity', 'D', 'Physics', 'Medium'),
('Science', '11th', 'The pH of pure water is?', '5', '6', '7', '8', 'C', 'Chemistry', 'Easy'),
('Science', '11th', 'What is the powerhouse of the cell?', 'Nucleus', 'Mitochondria', 'Ribosome', 'Golgi Body', 'B', 'Biology', 'Easy'),
('Science', '11th', 'Solve: If 2x + 5 = 15, find x', '4', '5', '6', '7', 'B', 'Mathematics', 'Easy'),
('Science', '11th', 'Which element has atomic number 6?', 'Nitrogen', 'Oxygen', 'Carbon', 'Boron', 'C', 'Chemistry', 'Easy'),

-- Science 12th
('Science', '12th', 'What is the formula for Ohm''s Law?', 'V = IR', 'V = I/R', 'I = VR', 'R = VI', 'A', 'Physics', 'Easy'),
('Science', '12th', 'Which programming paradigm does Python primarily support?', 'Procedural only', 'Object-Oriented only', 'Multi-paradigm', 'Functional only', 'C', 'Computer Science', 'Medium'),
('Science', '12th', 'What is the derivative of sin(x)?', '-cos(x)', 'cos(x)', '-sin(x)', 'tan(x)', 'B', 'Mathematics', 'Medium'),
('Science', '12th', 'Mendel''s law of segregation applies to?', 'RNA', 'Alleles', 'Proteins', 'Chromosomes', 'B', 'Biology', 'Medium'),
('Science', '12th', 'The speed of light in vacuum is approximately?', '2×10⁸ m/s', '3×10⁸ m/s', '4×10⁸ m/s', '3×10⁶ m/s', 'B', 'Physics', 'Easy'),
('Science', '12th', 'What does NaOH represent?', 'Sodium Hydroxide', 'Sodium Hypochlorite', 'Nickel Oxide', 'Nitrogen Hydroxide', 'A', 'Chemistry', 'Easy'),
('Science', '12th', 'If a matrix A is 3×4 and B is 4×2, the product AB is of order?', '3×2', '4×4', '2×3', '3×4', 'A', 'Mathematics', 'Medium'),
('Science', '12th', 'What is Binary Search time complexity?', 'O(n)', 'O(n²)', 'O(log n)', 'O(1)', 'C', 'Computer Science', 'Hard'),
('Science', '12th', 'What hormone regulates blood sugar?', 'Adrenaline', 'Insulin', 'Thyroxine', 'Glucagon', 'B', 'Biology', 'Medium'),
('Science', '12th', 'E=mc² was given by?', 'Newton', 'Bohr', 'Einstein', 'Faraday', 'C', 'Physics', 'Easy'),

-- =============================================
-- APTITUDE QUESTIONS - COMMERCE STREAM
-- =============================================
('Commerce', '11th', 'What is GDP?', 'General Domestic Product', 'Gross Domestic Product', 'Government Domestic Policy', 'Gross Data Product', 'B', 'Economics', 'Easy'),
('Commerce', '11th', 'Double-entry bookkeeping means?', 'Writing entries twice', 'Every debit has an equal credit', 'Two people record entries', 'Two ledgers maintained', 'B', 'Accountancy', 'Medium'),
('Commerce', '11th', 'What is the full form of GST?', 'Goods and Services Tax', 'General Sales Tax', 'Government Service Tax', 'Gross Sales Tax', 'A', 'Business Studies', 'Easy'),
('Commerce', '11th', 'Which market structure has only one seller?', 'Oligopoly', 'Monopoly', 'Duopoly', 'Perfect Competition', 'B', 'Economics', 'Easy'),
('Commerce', '11th', 'A balance sheet shows?', 'Profits and Losses', 'Assets, Liabilities and Equity', 'Cash Flow only', 'Revenue only', 'B', 'Accountancy', 'Medium'),
('Commerce', '11th', 'What does ROI stand for?', 'Return on Investment', 'Rate of Inflation', 'Risk of Insolvency', 'Revenue Over Income', 'A', 'Business Studies', 'Easy'),
('Commerce', '11th', 'Law of demand states: as price increases, demand?', 'Increases', 'Decreases', 'Stays same', 'Doubles', 'B', 'Economics', 'Easy'),
('Commerce', '11th', 'If cost price = ₹500 and profit = 20%, selling price is?', '₹550', '₹580', '₹600', '₹620', 'C', 'Mathematics', 'Medium'),
('Commerce', '11th', 'A cheque is a?', 'Currency Note', 'Negotiable Instrument', 'Bond', 'Debenture', 'B', 'Business Studies', 'Medium'),
('Commerce', '11th', 'Depreciation is charged on?', 'Current Assets', 'Fixed Assets', 'Liabilities', 'Capital', 'B', 'Accountancy', 'Easy'),

-- =============================================
-- APTITUDE QUESTIONS - ARTS STREAM
-- =============================================
('Arts', '11th', 'Which period is known as the Renaissance?', '10th-11th century', '14th-17th century', '18th-19th century', '20th century', 'B', 'History', 'Medium'),
('Arts', '11th', 'Who wrote "Pride and Prejudice"?', 'Emily Brontë', 'Jane Austen', 'Virginia Woolf', 'George Eliot', 'B', 'Literature', 'Easy'),
('Arts', '11th', 'Preamble of the Indian Constitution begins with?', 'We the Citizens', 'We the People of India', 'In the name of God', 'Justice for All', 'B', 'Political Science', 'Easy'),
('Arts', '11th', 'Sigmund Freud is associated with?', 'Behaviourism', 'Psychoanalysis', 'Humanism', 'Cognitivism', 'B', 'Psychology', 'Medium'),
('Arts', '11th', 'The Yellow River flows through?', 'India', 'Japan', 'China', 'Korea', 'C', 'Geography', 'Easy'),
('Arts', '11th', 'Keynesian economics focuses on?', 'Free markets', 'Government intervention', 'Monetary policy only', 'Laissez-faire', 'B', 'Sociology/Economics', 'Hard'),
('Arts', '11th', 'The study of languages is called?', 'Ethnology', 'Anthropology', 'Linguistics', 'Philology', 'C', 'Literature', 'Medium'),
('Arts', '11th', 'Who painted the Mona Lisa?', 'Michelangelo', 'Raphael', 'Leonardo da Vinci', 'Donatello', 'C', 'Fine Arts', 'Easy'),
('Arts', '11th', 'Which is the largest democracy in the world?', 'USA', 'UK', 'India', 'Brazil', 'C', 'Political Science', 'Easy'),
('Arts', '11th', 'Maslow''s hierarchy of needs top level is?', 'Safety', 'Love and Belonging', 'Esteem', 'Self-Actualization', 'D', 'Psychology', 'Medium');

-- =============================================
-- CAREERS
-- =============================================
INSERT INTO careers (name, stream, description, avg_salary, growth_rate, required_skills, icon) VALUES
-- Science careers
('Software Engineer', 'Science', 'Design, develop and maintain software systems and applications', '₹8-25 LPA', 'Very High (25%+)', '["Programming", "Data Structures", "Algorithms", "Problem Solving", "Communication"]', 'code'),
('Data Scientist', 'Science', 'Analyze complex data to help organizations make better decisions', '₹10-30 LPA', 'High (20%+)', '["Statistics", "Machine Learning", "Python", "SQL", "Data Visualization"]', 'chart-bar'),
('Medical Doctor', 'Science', 'Diagnose and treat patients, promote health and prevent disease', '₹8-50 LPA', 'Moderate (12%)', '["Biology", "Chemistry", "Communication", "Problem Solving", "Empathy"]', 'heart'),
('Mechanical Engineer', 'Science', 'Design, develop and test mechanical systems and devices', '₹5-20 LPA', 'Moderate (10%)', '["Physics", "Mathematics", "CAD", "Problem Solving", "Technical Drawing"]', 'cog'),
('Biotechnologist', 'Science', 'Apply biological principles and technology to develop new products', '₹5-18 LPA', 'High (15%+)', '["Biology", "Chemistry", "Research", "Lab Skills", "Data Analysis"]', 'flask'),

-- Commerce careers
('Chartered Accountant', 'Commerce', 'Provide financial advice, audit accounts and manage taxation', '₹8-40 LPA', 'Stable (8%)', '["Accountancy", "Taxation", "Finance", "Analytical Thinking", "Attention to Detail"]', 'calculator'),
('Investment Banker', 'Commerce', 'Help companies raise capital and advise on mergers and acquisitions', '₹15-60 LPA', 'High (15%)', '["Finance", "Economics", "Valuation", "Communication", "Negotiation"]', 'trending-up'),
('Marketing Manager', 'Commerce', 'Develop and implement marketing strategies to promote products', '₹6-25 LPA', 'High (12%)', '["Marketing", "Communication", "Creativity", "Data Analysis", "Leadership"]', 'bullhorn'),
('Business Analyst', 'Commerce', 'Analyze business processes and recommend improvements', '₹6-20 LPA', 'Very High (25%)', '["Analytics", "Business Acumen", "SQL", "Communication", "Problem Solving"]', 'briefcase'),
('HR Manager', 'Commerce', 'Oversee recruitment, training and employee relations', '₹5-18 LPA', 'Moderate (10%)', '["Communication", "Leadership", "Psychology", "Organization", "Conflict Resolution"]', 'users'),

-- Arts careers
('UX/UI Designer', 'Arts', 'Design user-friendly interfaces and experiences for digital products', '₹6-22 LPA', 'Very High (22%)', '["Design Thinking", "Creativity", "User Research", "Figma", "Communication"]', 'palette'),
('Journalist', 'Arts', 'Research, write and report news stories for various media', '₹3-15 LPA', 'Changing (5%)', '["Writing", "Research", "Communication", "Critical Thinking", "Networking"]', 'newspaper'),
('Lawyer', 'Any', 'Represent clients in legal matters and provide legal advice', '₹5-40 LPA', 'Stable (9%)', '["Logical Reasoning", "Communication", "Research", "Negotiation", "Ethics"]', 'scale'),
('Psychologist', 'Arts', 'Study human behavior and help people manage psychological issues', '₹4-20 LPA', 'High (14%)', '["Empathy", "Communication", "Research", "Ethics", "Problem Solving"]', 'brain'),
('Content Creator', 'Any', 'Create engaging content for digital platforms and media', '₹3-20 LPA', 'Very High (30%)', '["Creativity", "Communication", "Video Editing", "Social Media", "Storytelling"]', 'video');

-- =============================================
-- SKILLS
-- =============================================
INSERT INTO skills (name, category, description) VALUES
('Python Programming', 'Technical', 'Writing code in Python for data analysis, web development, and automation'),
('Data Structures & Algorithms', 'Technical', 'Understanding of arrays, trees, graphs, sorting, and searching'),
('SQL & Databases', 'Technical', 'Querying and managing relational databases'),
('Machine Learning', 'Technical', 'Building predictive models using ML algorithms'),
('Statistics & Probability', 'Analytical', 'Mathematical foundation for data analysis'),
('Financial Analysis', 'Analytical', 'Analyzing financial statements and metrics'),
('Digital Marketing', 'Business', 'SEO, social media, content, and paid advertising'),
('Communication Skills', 'Soft Skills', 'Written and verbal communication for professional settings'),
('Leadership', 'Soft Skills', 'Leading teams and managing projects effectively'),
('Creative Thinking', 'Soft Skills', 'Generating innovative ideas and solutions'),
('UI/UX Design', 'Creative', 'Designing user interfaces and experiences'),
('Video Editing', 'Creative', 'Editing videos for various digital platforms'),
('Research & Analysis', 'Analytical', 'Systematic investigation and data interpretation'),
('Public Speaking', 'Soft Skills', 'Presenting ideas confidently to an audience'),
('Legal Writing', 'Technical', 'Writing legal documents, contracts, and briefs');

-- =============================================
-- SKILL RESOURCES
-- =============================================
INSERT INTO skill_resources (skill_id, title, resource_type, url, platform, duration, is_free) VALUES
(1, 'Python for Everybody - Full Course', 'Course', 'https://www.coursera.org/specializations/python', 'Coursera', '2 months', FALSE),
(1, 'Python Tutorial - W3Schools', 'Article', 'https://www.w3schools.com/python/', 'W3Schools', 'Self-paced', TRUE),
(1, 'Automate the Boring Stuff with Python', 'Book', 'https://automatetheboringstuff.com/', 'Online Book', 'Self-paced', TRUE),
(2, 'Data Structures Easy to Advanced - Full Course', 'Video', 'https://www.youtube.com/watch?v=RBSGKlAvoiM', 'YouTube', '8 hours', TRUE),
(2, 'LeetCode Practice Problems', 'Practice', 'https://leetcode.com/', 'LeetCode', 'Ongoing', TRUE),
(3, 'SQL Tutorial for Beginners', 'Video', 'https://www.youtube.com/watch?v=HXV3zeQKqGY', 'YouTube', '4 hours', TRUE),
(3, 'Mode SQL Tutorial', 'Course', 'https://mode.com/sql-tutorial/', 'Mode Analytics', '3 hours', TRUE),
(4, 'Machine Learning Specialization', 'Course', 'https://www.coursera.org/specializations/machine-learning-introduction', 'Coursera', '3 months', FALSE),
(5, 'Khan Academy Statistics', 'Course', 'https://www.khanacademy.org/math/statistics-probability', 'Khan Academy', 'Self-paced', TRUE),
(6, 'Financial Analysis & Valuation', 'Course', 'https://www.edx.org/course/financial-analysis', 'edX', '6 weeks', FALSE),
(7, 'Google Digital Marketing Course', 'Course', 'https://learndigital.withgoogle.com/', 'Google', '40 hours', TRUE),
(8, 'Communication Skills - LinkedIn Learning', 'Course', 'https://www.linkedin.com/learning/', 'LinkedIn', '2 hours', FALSE),
(10, 'IDEO Design Thinking', 'Article', 'https://designthinking.ideo.com/', 'IDEO', 'Self-paced', TRUE),
(11, 'Figma Tutorial for Beginners', 'Video', 'https://www.youtube.com/watch?v=FTFaQWZBqQ8', 'YouTube', '2 hours', TRUE),
(12, 'DaVinci Resolve Full Tutorial', 'Video', 'https://www.youtube.com/watch?v=63Ln33O4p4c', 'YouTube', '3 hours', TRUE);
