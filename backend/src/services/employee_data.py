"""
In-memory employee dataset for suggestions.
Includes at least 50 employees with diverse skills.
"""

EMPLOYEES = [
    # Web Development
    {"employeeId": "1001", "name": "Alice Johnson", "primarySkills": ["React", "JavaScript", "TypeScript"], "secondarySkills": ["Node.js", "CSS", "HTML", "Git", "Redux"]},
    {"employeeId": "1002", "name": "Bob Smith", "primarySkills": ["Python", "Django", "FastAPI"], "secondarySkills": ["PostgreSQL", "Docker", "Redis", "Celery", "AWS"]},
    {"employeeId": "1003", "name": "Carol Williams", "primarySkills": ["Vue", "JavaScript", "Nuxt"], "secondarySkills": ["TypeScript", "Tailwind", "Vuex", "Vite"]},
    {"employeeId": "1004", "name": "David Brown", "primarySkills": ["Angular", "TypeScript", "RxJS"], "secondarySkills": ["NgRx", "Jasmine", "Karma", "HTML", "CSS"]},
    {"employeeId": "1005", "name": "Emma Davis", "primarySkills": ["React", "TypeScript", "Next.js"], "secondarySkills": ["GraphQL", "Apollo", "Vercel", "Tailwind", "Jest"]},
    
    # Backend Development
    {"employeeId": "1006", "name": "Frank Miller", "primarySkills": ["Python", "Flask", "SQLAlchemy"], "secondarySkills": ["PostgreSQL", "MySQL", "Redis", "Pytest"]},
    {"employeeId": "1007", "name": "Grace Wilson", "primarySkills": ["Java", "Spring Boot", "Hibernate"], "secondarySkills": ["MySQL", "MongoDB", "Kafka", "JUnit", "Maven"]},
    {"employeeId": "1008", "name": "Henry Moore", "primarySkills": ["Node.js", "Express", "MongoDB"], "secondarySkills": ["JavaScript", "TypeScript", "Redis", "Jest", "Docker"]},
    {"employeeId": "1009", "name": "Iris Taylor", "primarySkills": ["Go", "Gin", "gRPC"], "secondarySkills": ["PostgreSQL", "Redis", "Docker", "Kubernetes"]},
    {"employeeId": "1010", "name": "Jack Anderson", "primarySkills": ["Ruby", "Ruby on Rails", "ActiveRecord"], "secondarySkills": ["PostgreSQL", "Redis", "RSpec", "Sidekiq"]},
    
    # Cloud & DevOps
    {"employeeId": "1011", "name": "Karen Thomas", "primarySkills": ["AWS", "Terraform", "CloudFormation"], "secondarySkills": ["Python", "Bash", "Docker", "Jenkins", "Ansible"]},
    {"employeeId": "1012", "name": "Leo Jackson", "primarySkills": ["Azure", "ARM Templates", "PowerShell"], "secondarySkills": ["C#", "Docker", "Kubernetes", "Terraform"]},
    {"employeeId": "1013", "name": "Maria White", "primarySkills": ["Docker", "Kubernetes", "Helm"], "secondarySkills": ["Linux", "Bash", "Python", "Prometheus", "Grafana"]},
    {"employeeId": "1014", "name": "Nathan Harris", "primarySkills": ["Jenkins", "GitLab CI", "GitHub Actions"], "secondarySkills": ["Docker", "Bash", "Python", "Ansible"]},
    {"employeeId": "1015", "name": "Olivia Martin", "primarySkills": ["Terraform", "Ansible", "Packer"], "secondarySkills": ["AWS", "Azure", "Python", "Bash", "Git"]},
    
    # Data & AI
    {"employeeId": "1016", "name": "Paul Thompson", "primarySkills": ["Python", "Pandas", "NumPy"], "secondarySkills": ["Scikit-learn", "Matplotlib", "Jupyter", "SQL"]},
    {"employeeId": "1017", "name": "Quinn Garcia", "primarySkills": ["TensorFlow", "Keras", "Python"], "secondarySkills": ["PyTorch", "Scikit-learn", "NumPy", "Pandas", "Docker"]},
    {"employeeId": "1018", "name": "Rachel Martinez", "primarySkills": ["PyTorch", "Python", "CUDA"], "secondarySkills": ["TensorFlow", "NumPy", "Docker", "AWS"]},
    {"employeeId": "1019", "name": "Samuel Robinson", "primarySkills": ["SQL", "PostgreSQL", "MySQL"], "secondarySkills": ["Python", "Snowflake", "DBT", "Tableau"]},
    {"employeeId": "1020", "name": "Tina Clark", "primarySkills": ["Apache Spark", "Scala", "PySpark"], "secondarySkills": ["Python", "Hadoop", "Kafka", "AWS", "Databricks"]},
    
    # Mobile Development
    {"employeeId": "1021", "name": "Uma Rodriguez", "primarySkills": ["Swift", "iOS", "UIKit"], "secondarySkills": ["SwiftUI", "Core Data", "Combine", "XCTest"]},
    {"employeeId": "1022", "name": "Victor Lewis", "primarySkills": ["Kotlin", "Android", "Jetpack Compose"], "secondarySkills": ["Java", "Room", "Retrofit", "Coroutines"]},
    {"employeeId": "1023", "name": "Wendy Lee", "primarySkills": ["React Native", "JavaScript", "Redux"], "secondarySkills": ["TypeScript", "Expo", "React", "Jest"]},
    {"employeeId": "1024", "name": "Xavier Walker", "primarySkills": ["Flutter", "Dart", "Provider"], "secondarySkills": ["Firebase", "BLoC", "GetX", "Android"]},
    
    # Database & Data Engineering
    {"employeeId": "1025", "name": "Yara Hall", "primarySkills": ["PostgreSQL", "SQL", "PL/pgSQL"], "secondarySkills": ["Python", "Redis", "MongoDB", "Docker"]},
    {"employeeId": "1026", "name": "Zack Allen", "primarySkills": ["MongoDB", "NoSQL", "Mongoose"], "secondarySkills": ["Node.js", "Redis", "PostgreSQL", "Docker"]},
    {"employeeId": "1027", "name": "Amy Young", "primarySkills": ["Redis", "Caching", "Lua"], "secondarySkills": ["Python", "Node.js", "Docker", "PostgreSQL"]},
    {"employeeId": "1028", "name": "Ben Hernandez", "primarySkills": ["Elasticsearch", "Kibana", "Logstash"], "secondarySkills": ["Python", "Java", "Docker", "AWS"]},
    {"employeeId": "1029", "name": "Chloe King", "primarySkills": ["Apache Kafka", "Event Streaming", "Java"], "secondarySkills": ["Python", "Scala", "Docker", "Kubernetes"]},
    {"employeeId": "1030", "name": "Dylan Wright", "primarySkills": ["Airflow", "Python", "ETL"], "secondarySkills": ["SQL", "Docker", "AWS", "Spark", "DBT"]},
    
    # Security & Testing
    {"employeeId": "1031", "name": "Eva Lopez", "primarySkills": ["Cybersecurity", "Penetration Testing", "Python"], "secondarySkills": ["Bash", "Metasploit", "Burp Suite", "Nmap"]},
    {"employeeId": "1032", "name": "Felix Hill", "primarySkills": ["Selenium", "Test Automation", "Python"], "secondarySkills": ["Java", "JavaScript", "Cypress", "Pytest"]},
    {"employeeId": "1033", "name": "Gina Scott", "primarySkills": ["Cypress", "JavaScript", "E2E Testing"], "secondarySkills": ["TypeScript", "Playwright", "Jest", "React"]},
    
    # Full Stack
    {"employeeId": "1034", "name": "Hugo Green", "primarySkills": ["React", "Node.js", "MongoDB"], "secondarySkills": ["Express", "JavaScript", "TypeScript", "Docker", "AWS"]},
    {"employeeId": "1035", "name": "Ivy Adams", "primarySkills": ["Python", "React", "FastAPI"], "secondarySkills": ["PostgreSQL", "TypeScript", "Docker", "Redis"]},
    {"employeeId": "1036", "name": "Jake Baker", "primarySkills": ["Vue", "Python", "Django"], "secondarySkills": ["PostgreSQL", "JavaScript", "Docker", "Celery"]},
    {"employeeId": "1037", "name": "Kara Gonzalez", "primarySkills": ["Angular", "Java", "Spring Boot"], "secondarySkills": ["TypeScript", "MySQL", "Docker", "Kubernetes"]},
    
    # Specialized Technologies
    {"employeeId": "1038", "name": "Liam Nelson", "primarySkills": ["C++", "Systems Programming", "Embedded"], "secondarySkills": ["C", "Python", "Linux", "CMake"]},
    {"employeeId": "1039", "name": "Mia Carter", "primarySkills": ["Rust", "Systems Programming", "WebAssembly"], "secondarySkills": ["C++", "Python", "Docker", "Linux"]},
    {"employeeId": "1040", "name": "Noah Mitchell", "primarySkills": ["C#", ".NET Core", "ASP.NET"], "secondarySkills": ["Azure", "SQL Server", "Entity Framework", "Blazor"]},
    {"employeeId": "1041", "name": "Olivia Perez", "primarySkills": ["PHP", "Laravel", "Symfony"], "secondarySkills": ["MySQL", "JavaScript", "Vue", "Redis", "Docker"]},
    {"employeeId": "1042", "name": "Peter Roberts", "primarySkills": ["Elixir", "Phoenix", "OTP"], "secondarySkills": ["PostgreSQL", "Erlang", "Docker", "JavaScript"]},
    
    # Additional Specialists
    {"employeeId": "1043", "name": "Quincy Turner", "primarySkills": ["GraphQL", "Apollo", "Node.js"], "secondarySkills": ["React", "TypeScript", "PostgreSQL", "Docker"]},
    {"employeeId": "1044", "name": "Ruby Phillips", "primarySkills": ["Blockchain", "Solidity", "Web3"], "secondarySkills": ["JavaScript", "Ethereum", "Truffle", "React"]},
    {"employeeId": "1045", "name": "Sam Campbell", "primarySkills": ["Unity", "C#", "Game Development"], "secondarySkills": ["Blender", "Shader Programming", "Physics"]},
    {"employeeId": "1046", "name": "Tara Parker", "primarySkills": ["Figma", "UI/UX Design", "Prototyping"], "secondarySkills": ["HTML", "CSS", "JavaScript", "Adobe XD"]},
    {"employeeId": "1047", "name": "Ulysses Evans", "primarySkills": ["Git", "GitHub", "GitLab"], "secondarySkills": ["Bash", "Python", "CI/CD", "Docker"]},
    {"employeeId": "1048", "name": "Violet Edwards", "primarySkills": ["Linux", "Bash", "System Administration"], "secondarySkills": ["Python", "Ansible", "Docker", "Nginx"]},
    {"employeeId": "1049", "name": "Wade Collins", "primarySkills": ["Nginx", "Apache", "Load Balancing"], "secondarySkills": ["Linux", "Docker", "HAProxy", "Bash"]},
    {"employeeId": "1050", "name": "Xena Stewart", "primarySkills": ["RabbitMQ", "Message Queuing", "Erlang"], "secondarySkills": ["Python", "Node.js", "Docker", "Kubernetes"]},
    
    # More Web/Mobile
    {"employeeId": "1051", "name": "Yasmin Sanchez", "primarySkills": ["Svelte", "JavaScript", "SvelteKit"], "secondarySkills": ["TypeScript", "Vite", "Tailwind", "Node.js"]},
    {"employeeId": "1052", "name": "Zane Morris", "primarySkills": ["Remix", "React", "TypeScript"], "secondarySkills": ["Node.js", "Prisma", "PostgreSQL", "Tailwind"]},
    {"employeeId": "1053", "name": "Aria Rogers", "primarySkills": ["Astro", "JavaScript", "Static Sites"], "secondarySkills": ["React", "Vue", "Markdown", "TypeScript"]},
]

def get_all_employees():
    """Return all employees in the dataset"""
    return EMPLOYEES

def get_employee_by_id(employee_id: str):
    """Get a specific employee by ID"""
    for emp in EMPLOYEES:
        if emp["employeeId"] == employee_id:
            return emp
    return None
