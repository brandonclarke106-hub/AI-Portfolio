"""
ALL THE WORDS ON THE SITE LIVE HERE.

Edit this file, then run:  python manage.py load_content
Render runs that command on every deploy, so this file is the source of truth:
edits made in /admin to projects, skills or experience are overwritten.

Anything left out or blank shows as "Coming soon" on the site (or is hidden).
"""

PROFILE = {
    'name': 'Brandon Clarke',
    'headline': 'I build AI tools that solve business problems.',
    'intro': (
        "I'm a Baylor MBA candidate with a background in marketing and government affairs. "
        'Here is what I have built with AI, and what I learned along the way.'
    ),
    'bio': """I'm an MBA candidate at Baylor University, where I also earned a BBA in marketing and political science. I like work that sits between business and technology: finding a slow or messy process, then building something that makes it easier.

In summer 2026 I was a government affairs intern at the National Mining Association in Washington, DC. I built a master list and a global map of member companies' mines, along with a database for senior staff to track legislation in Congress. Before that I led a seven-person marketing team for the AC Hotel in downtown Waco and interned for Congressman Pete Sessions.

My AI projects follow the same thread. They cover workflow automation, chatbots, machine learning and web apps, and each one starts with a practical problem.""",
    'email': '',        # public! only add it if you want it on the site
    'github': 'https://github.com/brandonclarke106-hub',
    'linkedin': 'https://www.linkedin.com/in/brandon-clarke22',
    'photo': '',        # static path, e.g. 'portfolio/img/me.jpg'
    'resume_pdf': 'portfolio/Brandon-Clarke-Resume.pdf',  # shows phone and email
}

# Each project may also have: summary, description, business_problem,
# key_features (one per line), role, challenges, lessons_learned,
# github_url, demo_url, image, image_alt, video, video_cover.
# `image` is a static path; the .svg files are stand-ins until there are screenshots.
PROJECTS = [
    {
        'slug': 'n8n-agent-workflow',
        'title': 'Handyman Quote Workflow (n8n)',
        'category': 'AI Automation',
        'summary': 'Four AI agents turn a handyman request into an itemized quote and three proposed appointment times, sent by email.',
        'business_problem': (
            'A small handyman company has to read every request, work out which service the customer means, '
            'look up prices and travel fees, find a time, and write back. Doing that by hand is slow, '
            'and a slow or wrong quote can lose the job.'
        ),
        'tools_used': 'n8n, OpenAI GPT-5 mini, Google Sheets, Gmail, JavaScript, Docker',
        'key_features': (
            'Understands plain-language requests and matches them to the right service\n'
            'Sends unclear requests to the owner instead of guessing\n'
            'Looks up every price in a spreadsheet, so the owner can change prices without touching the workflow\n'
            'Adds up the total in code rather than asking the AI to do math\n'
            'Proposes three appointment times based on how urgent the job is'
        ),
        'role': (
            'I designed and built this workflow for my midterm, using AI as a development partner. '
            'I split the job between four agents, wrote their instructions, and connected the '
            'spreadsheets and email.'
        ),
        'challenges': (
            "Customers don't use the names in the price list, and an AI that guesses could send out a wrong quote. "
            'I had the intake agent match requests by meaning and flag anything unclear for the owner. '
            'Pricing comes only from the spreadsheet.'
        ),
        'lessons_learned': (
            'Let AI handle language and judgment, and let code handle the math. Giving each agent one small job '
            'also makes it easier to find out which step went wrong.'
        ),
        'image': 'portfolio/img/projects/n8n-agent-workflow.svg',
        'image_alt': 'Diagram: a customer form goes to an intake agent. Unclear requests are emailed to the owner; the rest pass through pricing, total, scheduling and email steps to the customer.',
    },
    {
        'slug': 'job-search-agent',
        'title': 'Job Search Agent (n8n)',
        'category': 'AI Automation',
        'summary': 'A chat assistant that finds real job listings for college students and saves them to a Google Sheet.',
        'business_problem': (
            'Job hunting means repeating the same searches and copying listings into a tracker by hand. '
            'A general chatbot can talk about jobs, but it may invent listings that do not exist.'
        ),
        'tools_used': 'n8n, OpenAI GPT-5, Adzuna API, Google Sheets, Docker',
        'key_features': (
            'Asks for your major, interests and location before it searches\n'
            'Searches live US job listings through Adzuna\n'
            'Tries a broader search when the first one finds nothing\n'
            'Saves each job to a spreadsheet without adding it twice'
        ),
        'role': 'I built this as a guided class lab, connecting the agent to the job search service and my Google Sheet.',
        'challenges': (
            "The agent has to talk to a person and fill in a spreadsheet at the same time. A set output format "
            'keeps the friendly reply separate from the job data.'
        ),
        'lessons_learned': (
            'An agent is more than a chat window. Tools give it real information, memory keeps the conversation '
            'going, and clear rules keep it from making things up.'
        ),
        'image': 'portfolio/img/projects/job-search-agent.svg',
        'image_alt': 'Diagram: a student chats with a job agent, which uses Adzuna search and memory, then replies in chat and saves jobs to a Google Sheet.',
    },
    {
        'slug': 'project-communication-agent',
        'title': 'Project Communication Agent (n8n)',
        'category': 'AI Automation',
        'summary': 'A workflow that drafts messages about a project delay for three audiences, then waits for a manager to approve them.',
        'business_problem': (
            'When a project slips, the sponsor, the team and the customer each need a different message. '
            'Writing all three takes time, and one careless promise to a customer can be costly.'
        ),
        'tools_used': 'n8n, OpenAI GPT-5 mini, Claude, Docker',
        'key_features': (
            'Turns one short form into three messages, each written for its audience\n'
            'Uses only the facts it is given and says when something is unknown\n'
            'Gives the manager a checklist to review before sending\n'
            'Holds every message until a person approves it (the demo only simulates sending)'
        ),
        'role': 'I set this up as a class demo, using Claude to help design and generate the workflow.',
        'challenges': (
            'The AI should save time without speaking for the manager. An approval step keeps a person in charge of what goes out.'
        ),
        'lessons_learned': 'AI can prepare the message, but a person should own the decision to send it.',
        'image': 'portfolio/img/projects/project-communication-agent.svg',
        'image_alt': 'Diagram: a delay is reported on a form, AI drafts three messages, and a manager approves or rejects them.',
    },
    {
        'slug': 'chatbot',
        'title': 'History Helper Chatbot',
        'category': 'Conversational AI',
        'summary': 'A chatbot that helps college students research the Spanish-American War.',
        'business_problem': (
            'Students can spend hours gathering background before they start writing a history paper. '
            'This chatbot puts the basics in one place so they can get to the writing sooner.'
        ),
        'tools_used': 'Chatbase',
        'key_features': (
            'Answers questions about the Spanish-American War\n'
            'Draws on three sources I selected\n'
            'Offers starter questions for students who are unsure what to ask\n'
            'Runs in a web browser'
        ),
        'role': (
            'I came up with the idea, chose the sources and built the chatbot. It was inspired by a paper topic '
            'from my sophomore year, when I was studying political science.'
        ),
        'demo_url': 'https://www.chatbase.co/I7H0eKrTAz1lNGRXyD796/help',
        'image': 'portfolio/img/projects/chatbot.png',
        'image_alt': 'The chatbot home screen, which says Hello I am Dave Your History Helper, with a question box and suggested questions.',
    },
    {
        'slug': 'machine-learning',
        'title': 'Handwritten Digit Recognition',
        'category': 'Machine Learning',
        'summary': 'A machine learning model that reads handwritten numbers with 98% accuracy.',
        'business_problem': (
            'Banks, post offices and clinics still handle handwritten forms. Reading the numbers automatically '
            'saves typing and cuts down on entry mistakes.'
        ),
        'tools_used': 'Python, scikit-learn, Matplotlib',
        'key_features': (
            "Uses scikit-learn's built-in set of handwritten digits\n"
            'Classifies each digit by comparing it with its three closest matches (k-nearest neighbors)\n'
            'Got 442 of 450 test images right (98.2%)\n'
            'Shows which digits get mixed up in a confusion matrix'
        ),
        'role': 'I started this as a class exercise and finished it with help from AI.',
        'challenges': (
            'A model can look accurate just because it has already seen the answers. I held back a quarter of the '
            'images so the score comes only from digits it had never seen.'
        ),
        'lessons_learned': (
            'Accuracy is only part of the story. Looking at the eight mistakes shows where the model struggles: '
            'three of them were 8s.'
        ),
        'image': 'portfolio/img/projects/machine-learning.png',
        'image_alt': 'A grid of 24 handwritten digits with the guess the model made above each. One wrong guess is shown in orange.',
    },
    {
        'slug': 'pickleball-league',
        'title': 'Pickleball League Manager',
        'category': 'Web Development',
        'summary': 'A web app that plans a pickleball season, from game schedules and scores to the playoffs.',
        'business_problem': (
            'Running a league on paper means building schedules, collecting scores and working out standings by hand. '
            'It takes hours, and it is easy to give one team more games than another.'
        ),
        'tools_used': 'Python, Django, PostgreSQL, HTML and CSS, Render, Claude',
        'key_features': (
            'Builds a full season schedule for up to 8 courts\n'
            'Keeps the number of games as even as possible between teams\n'
            'Catches scores that break pickleball rules\n'
            'Creates standings and playoff brackets from the results\n'
            'Lets players look up their league by name, while only administrators can make changes'
        ),
        'role': 'I built this app with Claude as my coding partner and put it online with Render.',
        'challenges': (
            'Making a fair schedule is harder than it looks. With an odd number of teams, someone always sits out, '
            'and some teams ended up with two more games than others. The schedule now keeps every team within one game.'
        ),
        'lessons_learned': (
            'An app that works on my computer can still break online. Every login and form failed on Render at first '
            'because of a security setting, so now I test the live site too.'
        ),
        'github_url': 'https://github.com/brandonclarke106-hub/Django-Project-1',
        'demo_url': 'https://django-project-1-6g4l.onrender.com/league/',
        'image': 'portfolio/img/projects/pickleball-league.png',
        'image_alt': 'The night planner page, with a form for players, courts and games next to the resulting schedule summary.',
    },
    {
        'slug': 'langchain-agent',
        'title': 'LangChain Agent',
        'category': 'AI Agents',
        'tools_used': 'Python, LangChain',
        'image': 'portfolio/img/projects/langchain-agent.svg',
    },
    {
        'slug': 'google-ai-studio-media',
        'title': 'The Last Revelation: AI Movie Campaign',
        'category': 'Generative Media',
        'summary': 'A 30-second trailer and a set of posters for a made-up sci-fi horror movie, created with AI.',
        'description': (
            'In a future Waco run by AI data centers, a professor builds a smart hub that promises to help people. '
            'Its real purpose is to control them. The audience is horror fans and AI skeptics.'
        ),
        'business_problem': (
            'Movie posters and trailers usually take a design team, a film crew and a large budget. '
            'AI lets a small team test several looks for a campaign before spending money on production.'
        ),
        'tools_used': 'Google AI Studio',
        'key_features': (
            'An original story with its own characters, setting and target audience\n'
            'Three posters that try different looks, from neon cyberpunk to dark and quiet\n'
            'A 30-second trailer with sound\n'
            'A red eye, a rainy city and a glowing title that link the trailer to the posters'
        ),
        'role': 'I helped create the movie concept and used AI to turn it into posters and a trailer.',
        'challenges': (
            'AI makes every image from scratch, so characters and style can change from one to the next. '
            'Settling the cast, setting and visual style first kept the campaign consistent.'
        ),
        'lessons_learned': (
            'AI can make images quickly, but it needs a clear creative plan. '
            'Deciding who the audience is and how it should feel matters as much as the tool.'
        ),
        'image': 'portfolio/img/projects/last-revelation-posters.jpg',
        'image_alt': 'Three posters for The Last Revelation, showing a neon city, a close-up of the hero, and a giant face built from a tower.',
        'video': 'portfolio/video/last-revelation-trailer.mp4',
        'video_cover': 'portfolio/video/last-revelation-cover.jpg',
    },
]

SKILLS = [
    {'category': 'AI and agents', 'name': 'n8n'},
    {'category': 'AI and agents', 'name': 'OpenAI models'},
    {'category': 'AI and agents', 'name': 'Chatbase'},
    {'category': 'AI and agents', 'name': 'LangChain'},
    {'category': 'AI and agents', 'name': 'Google AI Studio'},
    {'category': 'Machine learning', 'name': 'scikit-learn'},
    {'category': 'Data and analytics', 'name': 'Excel', 'description': 'Certified'},
    {'category': 'Data and analytics', 'name': 'Tableau'},
    {'category': 'Data and analytics', 'name': 'Power BI'},
    {'category': 'Web development', 'name': 'Python'},
    {'category': 'Web development', 'name': 'Django'},
    {'category': 'Web development', 'name': 'HTML and Bootstrap'},
    {'category': 'Tools', 'name': 'Git and GitHub'},
    {'category': 'Tools', 'name': 'Docker'},
    {'category': 'Tools', 'name': 'Google Sheets'},
    {'category': 'Tools', 'name': 'Render'},
]

EXPERIENCE = [
    {
        'kind': 'work', 'title': 'Government Affairs Intern',
        'organization': 'National Mining Association, Washington, DC', 'dates': 'June 2026 – August 2026',
        'details': (
            'Created a master list of all mines owned and operated by member companies, with production figures, source links and congressional districts for US operations\n'
            'Built a global map of member-owned mines as a visual aid for future projects\n'
            'Developed a congressional tracking database for senior staff to monitor legislative priorities and active bills\n'
            'Led a cross-functional workforce development research project and delivered recommendations to the CEO, COO and senior management'
        ),
    },
    {
        'kind': 'work', 'title': 'Student Marketing Intern',
        'organization': 'AC Hotel by Marriott Waco Downtown', 'dates': 'August 2024 – December 2024',
        'details': (
            'Led a 7-person team in a $25,000 data-driven marketing rollout\n'
            'Analyzed data in Power BI, Tableau and Excel and presented findings to stakeholders\n'
            'Launched a $2,500 Opportunity Grant with a campaign across 8 platforms'
        ),
    },
    {
        'kind': 'work', 'title': 'Congressional Intern',
        'organization': 'Congressman Pete Sessions, Washington, DC', 'dates': 'January 2023 – May 2023',
        'details': (
            'Conducted financial analysis to support policy work on Social Security and international affairs\n'
            'Drafted correspondence and presentations advocating for legislative policies\n'
            'Organized a bipartisan press conference for Congressional Bill HR 100'
        ),
    },
    {
        'kind': 'education', 'title': 'Master of Business Administration',
        'organization': 'Baylor University', 'dates': 'December 2026', 'details': 'GPA 3.6',
    },
    {
        'kind': 'education', 'title': 'Bachelor of Business Administration, Marketing / Political Science',
        'organization': 'Baylor University', 'dates': 'December 2024',
        'details': (
            "GPA 3.6, Dean's List (August 2022 – December 2023)\n"
            'Junior / Senior Student Body Senator (August 2023 – December 2024)\n'
            'Baylor in DC study abroad program (January – May 2023)\n'
            'National Model United Nations Outstanding Delegation Award (2023)\n'
            'Spearheaded the creation of a $12,500 grant for leadership and multicultural initiatives'
        ),
    },
]
