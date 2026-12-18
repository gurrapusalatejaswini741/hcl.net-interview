"""Realistic .NET Developer practice question bank (not official or leaked HCL questions)."""

INTERVIEW_QUESTIONS = [
    {
        "id": "cs-b-1",
        "category": "C# Programming",
        "difficulty": "Beginner",
        "question": "What is the difference between value types and reference types in C#? Give two examples of each.",
        "expected_points": ["stack", "heap", "copy", "reference", "int", "struct", "class", "string"],
        "sample_answer": "Value types store the actual data directly, typically on the stack (e.g., int, bool, struct, enum), so copying creates an independent copy. Reference types store a memory reference pointing to the object on the heap (e.g., class, string, array, interface), so copying duplicates the reference.",
        "hint": "Think about where the actual data is stored in memory and what happens when you assign one variable to another."
    },
    {
        "id": "cs-b-2",
        "category": "C# Programming",
        "difficulty": "Beginner",
        "question": "Explain the four main pillars of OOP in C# with a real-world example.",
        "expected_points": ["encapsulation", "inheritance", "polymorphism", "abstraction", "class", "interface"],
        "sample_answer": "The four pillars are Encapsulation (hiding internal state via access modifiers and properties), Inheritance (reusing code through parent-child relationships), Polymorphism (same method name behaving differently via overriding or overloading), and Abstraction (exposing only essential details via abstract classes or interfaces).",
        "hint": "Remember A-P-I-E: Abstraction, Polymorphism, Inheritance, and Encapsulation."
    },
    {
        "id": "cs-i-1",
        "category": "C# Programming",
        "difficulty": "Intermediate",
        "question": "When would you choose an interface over an abstract class in C#?",
        "expected_points": ["multiple", "contract", "implementation", "state", "field", "constructor", "default"],
        "sample_answer": "Use an interface to define a contract that unrelated classes can implement, since C# supports implementing multiple interfaces. Use an abstract class when closely related classes share common state, fields, constructors, or base behavior.",
        "hint": "Consider single vs. multiple inheritance and whether you need shared fields or constructors."
    },
    {
        "id": "cs-i-2",
        "category": "C# Programming",
        "difficulty": "Intermediate",
        "question": "How do delegates and events work in C#, and how are Action and Func useful?",
        "expected_points": ["type-safe", "pointer", "callback", "event", "subscriber", "action", "func", "return"],
        "sample_answer": "A delegate is a type-safe reference to a method, enabling callbacks and multicast invocation. Events wrap delegates with restricted external access so subscribers can only attach or detach handlers (+=/-=). Action represents a delegate returning void, while Func represents a delegate returning a value.",
        "hint": "Think of delegates as function pointers and events as the publisher-subscriber wrapper around them."
    },
    {
        "id": "cs-a-1",
        "category": "C# Programming",
        "difficulty": "Advanced",
        "question": "How does async/await work under the hood in C#, and what is the difference between Task.Run and true async I/O?",
        "expected_points": ["state machine", "thread", "non-blocking", "synchronization", "i/o", "thread pool", "deadlock"],
        "sample_answer": "The compiler transforms an async method into a state machine that suspends execution at await without blocking the calling thread, resuming when the Task completes. True async I/O uses OS completion ports without holding a thread, whereas Task.Run offloads CPU-bound work onto a ThreadPool thread.",
        "hint": "Mention what the C# compiler generates and whether a thread sits idle during I/O."
    },
    {
        "id": "cs-a-2",
        "category": "C# Programming",
        "difficulty": "Advanced",
        "question": "Explain deferred execution in LINQ and the potential pitfalls of enumerating an IQueryable multiple times.",
        "expected_points": ["deferred", "immediate", "iqueryable", "ienumerable", "tolist", "database", "query"],
        "sample_answer": "LINQ queries using operators like Where or Select use deferred execution: they build an expression/iterator and only run when enumerated (foreach, ToList, First). Enumerating an IQueryable multiple times triggers repeated database queries; materializing with ToList() avoids redundant round trips.",
        "hint": "Think about when the SQL query actually executes against the database."
    },
    {
        "id": "dn-b-1",
        "category": ".NET Framework and .NET Core",
        "difficulty": "Beginner",
        "question": "What are CLR, CTS, and CLS in .NET?",
        "expected_points": ["common language runtime", "common type system", "common language specification", "execution", "memory", "interop"],
        "sample_answer": "CLR (Common Language Runtime) is the execution engine handling JIT compilation, garbage collection, and security. CTS (Common Type System) defines data types shared across .NET languages. CLS (Common Language Specification) defines the subset of rules ensuring cross-language interoperability.",
        "hint": "Focus on execution engine, shared types, and cross-language rules."
    },
    {
        "id": "dn-i-1",
        "category": ".NET Framework and .NET Core",
        "difficulty": "Intermediate",
        "question": "Explain the difference between Transient, Scoped, and Singleton lifetimes in ASP.NET Core Dependency Injection.",
        "expected_points": ["transient", "scoped", "singleton", "request", "lifetime", "captive", "instance"],
        "sample_answer": "Transient creates a new instance every time the service is requested. Scoped creates one instance per HTTP request. Singleton creates a single instance for the entire application lifetime. Avoid injecting a Scoped service into a Singleton (captive dependency).",
        "hint": "Tie each lifetime to how often a new object instance is created."
    },
    {
        "id": "dn-i-2",
        "category": ".NET Framework and .NET Core",
        "difficulty": "Intermediate",
        "question": "How does Garbage Collection work in .NET? What are generations 0, 1, and 2?",
        "expected_points": ["heap", "gen 0", "gen 1", "gen 2", "large object heap", "dispose", "finalize", "memory"],
        "sample_answer": ".NET GC uses generational mark-and-sweep collection on the managed heap. Short-lived objects start in Gen 0; survivors move to Gen 1, and long-lived objects move to Gen 2. Large objects (>85 KB) go directly to the Large Object Heap (LOH).",
        "hint": "Think about object lifespan and why scanning short-lived objects separately improves performance."
    },
    {
        "id": "dn-a-1",
        "category": ".NET Framework and .NET Core",
        "difficulty": "Advanced",
        "question": "How does the ASP.NET Core middleware pipeline work, and why does registration order matter?",
        "expected_points": ["requestdelegate", "next", "short-circuit", "order", "routing", "authentication", "authorization", "use", "run"],
        "sample_answer": "Middleware components form a chain of RequestDelegates executed sequentially for incoming requests and in reverse for outgoing responses. Registration order is critical—for example, ExceptionHandler comes early, UseRouting before UseAuthentication and UseAuthorization, and terminal middleware (app.Run) short-circuits the pipeline.",
        "hint": "Think of a Russian doll pipeline where requests flow in and responses flow back out."
    },
    {
        "id": "asp-b-1",
        "category": "ASP.NET and Web Development",
        "difficulty": "Beginner",
        "question": "What is a RESTful Web API, and what do the HTTP methods GET, POST, PUT, PATCH, and DELETE represent?",
        "expected_points": ["stateless", "get", "post", "put", "patch", "delete", "idempotent", "resource"],
        "sample_answer": "REST is a stateless architectural style modeling data as resources accessed via HTTP verbs: GET retrieves data, POST creates a resource, PUT replaces an entire resource, PATCH applies partial updates, and DELETE removes a resource. GET, PUT, and DELETE are idempotent.",
        "hint": "Highlight statelessness and which HTTP verbs are idempotent."
    },
    {
        "id": "asp-i-1",
        "category": "ASP.NET and Web Development",
        "difficulty": "Intermediate",
        "question": "Explain the difference between Authentication and Authorization in ASP.NET Core. When do you return 401 vs 403?",
        "expected_points": ["authentication", "authorization", "identity", "permission", "role", "401", "403", "jwt"],
        "sample_answer": "Authentication verifies who the user is (e.g., JWT bearer token or cookie). Authorization checks what the authenticated user is allowed to do (roles/policies). Return 401 Unauthorized when authentication fails or is missing, and 403 Forbidden when authenticated but lacking permission.",
        "hint": "Who are you vs. what are you allowed to access?"
    },
    {
        "id": "asp-a-1",
        "category": "ASP.NET and Web Development",
        "difficulty": "Advanced",
        "question": "In Entity Framework Core, how do you prevent the N+1 query problem and optimize read-only queries?",
        "expected_points": ["include", "eager loading", "asnotracking", "projection", "select", "lazy loading", "round trip"],
        "sample_answer": "Prevent N+1 queries by using eager loading (.Include/.ThenInclude) or projecting only needed columns with .Select(). For read-only queries, use .AsNoTracking() to skip change-tracker overhead and improve memory/CPU performance.",
        "hint": "Think about loading related entities in a single SQL query and skipping EF change tracking."
    },
    {
        "id": "sql-b-1",
        "category": "SQL and Database",
        "difficulty": "Beginner",
        "question": "What are the differences between DDL, DML, DCL, and TCL in SQL? Give one command for each.",
        "expected_points": ["create", "alter", "select", "insert", "update", "delete", "grant", "revoke", "commit", "rollback"],
        "sample_answer": "DDL (Data Definition Language) defines schema: CREATE, ALTER, DROP. DML (Data Manipulation Language) modifies/queries data: SELECT, INSERT, UPDATE, DELETE. DCL (Data Control Language) manages permissions: GRANT, REVOKE. TCL (Transaction Control Language) manages transactions: COMMIT, ROLLBACK.",
        "hint": "Break down each acronym: Definition, Manipulation, Control, Transaction."
    },
    {
        "id": "sql-i-1",
        "category": "SQL and Database",
        "difficulty": "Intermediate",
        "question": "Explain the difference between Clustered and Non-Clustered indexes in SQL Server.",
        "expected_points": ["physical", "sort", "one", "primary key", "pointer", "multiple", "b-tree", "lookup"],
        "sample_answer": "A Clustered index determines the physical storage order of rows in a table, so a table can have only one (usually the Primary Key). A Non-Clustered index maintains a separate B-tree structure with pointers to the actual data rows, and a table can have many.",
        "hint": "Compare a dictionary (sorted physically) with the index at the back of a textbook."
    },
    {
        "id": "sql-i-2",
        "category": "SQL and Database",
        "difficulty": "Intermediate",
        "question": "What is the difference between INNER JOIN, LEFT JOIN, RIGHT JOIN, and FULL OUTER JOIN?",
        "expected_points": ["matching", "null", "left", "right", "all", "rows"],
        "sample_answer": "INNER JOIN returns only matching rows from both tables. LEFT JOIN returns all rows from the left table plus matching rows from the right (NULL where unmatched). RIGHT JOIN does the opposite. FULL OUTER JOIN returns all rows from both tables with NULLs for non-matches.",
        "hint": "Describe what happens to unmatched rows in each join type."
    },
    {
        "id": "dsa-b-1",
        "category": "Programming and Problem Solving",
        "difficulty": "Beginner",
        "question": "How would you check if a string is a palindrome in C# without using built-in Reverse()?",
        "expected_points": ["two pointer", "left", "right", "loop", "compare", "o(n)", "o(1)", "case"],
        "sample_answer": "Use two pointers starting at left=0 and right=s.Length-1. Compare characters ignoring case/non-alphanumerics if required, advancing left and decrementing right until they meet. This runs in O(n) time and O(1) extra space.",
        "hint": "Compare characters from both ends moving toward the center."
    },
    {
        "id": "dsa-i-1",
        "category": "Programming and Problem Solving",
        "difficulty": "Intermediate",
        "question": "How would you find duplicate elements in an integer array in C# efficiently?",
        "expected_points": ["hashset", "dictionary", "linq", "groupby", "o(n)", "space", "frequency"],
        "sample_answer": "Iterate once using a HashSet<int> for seen elements and add items that fail seen.Add(x) to a duplicates set—this runs in O(n) time and O(n) space. Alternatively, use LINQ GroupBy with Where(g => g.Count() > 1).",
        "hint": "A HashSet lookup is O(1) on average."
    },
    {
        "id": "hr-b-1",
        "category": "HR and Communication",
        "difficulty": "Beginner",
        "question": "Tell me about yourself and why you want to join HCL Technologies as a .NET Developer.",
        "expected_points": ["education", "project", "skills", "c#", ".net", "hcl", "learning", "career"],
        "sample_answer": "Use a Present-Past-Future structure: briefly mention your degree and core .NET/C#/SQL skills, highlight a final-year or academic project showing problem-solving, and connect why HCL's enterprise engineering environment and learning culture align with your growth goals.",
        "hint": "Keep it structured (60–90 seconds): background, key project, skills, and why HCL."
    },
    {
        "id": "hr-i-1",
        "category": "HR and Communication",
        "difficulty": "Intermediate",
        "question": "Explain your final-year project: what problem did it solve, what was your specific role, and what technical challenge did you overcome?",
        "expected_points": ["problem", "architecture", "role", "challenge", "solution", "database", "outcome"],
        "sample_answer": "Use the STAR method: outline the Situation and Task, detail your specific Actions (architecture, APIs, database schema, debugging a bottleneck), and share measurable Results or lessons learned.",
        "hint": "Focus on *your* individual contribution and one concrete technical obstacle."
    }
]

MOCK_TEST_QUESTIONS = [
    {
        "id": "m-cs-1",
        "category": "C# Programming",
        "difficulty": "Beginner",
        "qtype": "mcq",
        "question": "Which keyword prevents a class from being inherited in C#?",
        "code": None,
        "options": ["static", "sealed", "abstract", "readonly"],
        "correct_indices": [1],
        "explanation": "The 'sealed' modifier prevents other classes from inheriting from that class."
    },
    {
        "id": "m-cs-2",
        "category": "C# Programming",
        "difficulty": "Intermediate",
        "qtype": "code",
        "question": "What will be the output of the following C# snippet?",
        "code": "string a = \"HCL\";\nstring b = a;\na = \"Tech\";\nConsole.WriteLine(b);",
        "options": ["Tech", "HCL", "null", "Compile-time error"],
        "correct_indices": [1],
        "explanation": "Strings are immutable in C#. Reassigning 'a' points 'a' to a new string object while 'b' still references \"HCL\"."
    },
    {
        "id": "m-cs-3",
        "category": "C# Programming",
        "difficulty": "Intermediate",
        "qtype": "multi",
        "question": "Which of the following are VALUE types in C#? (Select all that apply)",
        "code": None,
        "options": ["int", "string", "struct", "enum"],
        "correct_indices": [0, 2, 3],
        "explanation": "int, struct, and enum are value types stored inline/on the stack. string is a reference type."
    },
    {
        "id": "m-oop-1",
        "category": "OOP Concepts",
        "difficulty": "Beginner",
        "qtype": "mcq",
        "question": "Method overloading in C# is an example of which type of polymorphism?",
        "code": None,
        "options": ["Run-time polymorphism", "Compile-time polymorphism", "Dynamic binding", "Encapsulation"],
        "correct_indices": [1],
        "explanation": "Method overloading is resolved at compile time based on method signature (static/compile-time polymorphism)."
    },
    {
        "id": "m-oop-2",
        "category": "OOP Concepts",
        "difficulty": "Intermediate",
        "qtype": "mcq",
        "question": "Which combination of keywords correctly implements run-time method overriding in C#?",
        "code": None,
        "options": ["static / new", "virtual / override", "abstract / sealed", "const / readonly"],
        "correct_indices": [1],
        "explanation": "Base class methods marked 'virtual' (or 'abstract') are overridden in derived classes using the 'override' keyword."
    },
    {
        "id": "m-dn-1",
        "category": ".NET Framework",
        "difficulty": "Beginner",
        "qtype": "mcq",
        "question": "Which component converts Intermediate Language (IL/MSIL) into native machine code at runtime?",
        "code": None,
        "options": ["CTS", "CLS", "JIT Compiler", "NuGet"],
        "correct_indices": [2],
        "explanation": "The Just-In-Time (JIT) compiler inside the CLR compiles IL bytecode into native machine instructions when executed."
    },
    {
        "id": "m-dn-2",
        "category": ".NET Framework",
        "difficulty": "Intermediate",
        "qtype": "mcq",
        "question": "Where are objects larger than ~85,000 bytes allocated in the .NET managed heap?",
        "code": None,
        "options": ["Gen 0", "Gen 1", "Large Object Heap (LOH)", "Thread Stack"],
        "correct_indices": [2],
        "explanation": "Objects of 85,000 bytes or more bypass Gen 0/1 and go straight to the Large Object Heap (LOH), collected with Gen 2."
    },
    {
        "id": "m-asp-1",
        "category": "ASP.NET Core",
        "difficulty": "Intermediate",
        "qtype": "mcq",
        "question": "Which DI lifetime in ASP.NET Core creates one instance per HTTP request?",
        "code": None,
        "options": ["AddTransient", "AddScoped", "AddSingleton", "AddStatic"],
        "correct_indices": [1],
        "explanation": "AddScoped creates a single service instance per client HTTP request and disposes it when the request completes."
    },
    {
        "id": "m-api-1",
        "category": "Web API",
        "difficulty": "Beginner",
        "qtype": "mcq",
        "question": "Which HTTP status code indicates that a request is authenticated, but the user lacks permission to access the resource?",
        "code": None,
        "options": ["400 Bad Request", "401 Unauthorized", "403 Forbidden", "404 Not Found"],
        "correct_indices": [2],
        "explanation": "401 means unauthenticated; 403 Forbidden means authenticated but unauthorized/insufficient permissions."
    },
    {
        "id": "m-sql-1",
        "category": "SQL and Database",
        "difficulty": "Beginner",
        "qtype": "mcq",
        "question": "Which SQL clause is used to filter aggregated groups created by GROUP BY?",
        "code": None,
        "options": ["WHERE", "HAVING", "ORDER BY", "DISTINCT"],
        "correct_indices": [1],
        "explanation": "WHERE filters rows before grouping; HAVING filters groups after GROUP BY aggregation."
    },
    {
        "id": "m-sql-2",
        "category": "SQL and Database",
        "difficulty": "Intermediate",
        "qtype": "mcq",
        "question": "How many Clustered indexes can a single SQL Server table have?",
        "code": None,
        "options": ["Zero only", "One", "Up to 999", "Unlimited"],
        "correct_indices": [1],
        "explanation": "Because a clustered index defines the physical sort order of the table rows, only one clustered index is allowed per table."
    },
    {
        "id": "m-dsa-1",
        "category": "Data Structures and Algorithms",
        "difficulty": "Beginner",
        "qtype": "mcq",
        "question": "What is the time complexity of Binary Search on a sorted array of n elements?",
        "code": None,
        "options": ["O(1)", "O(log n)", "O(n)", "O(n log n)"],
        "correct_indices": [1],
        "explanation": "Binary search halves the search space on each comparison, yielding O(log n) worst-case time complexity."
    },
    {
        "id": "m-code-1",
        "category": "Coding Questions",
        "difficulty": "Intermediate",
        "qtype": "code",
        "question": "What does this LINQ snippet output?",
        "code": "int[] nums = { 1, 2, 3, 4, 5 };\nvar res = nums.Where(n => n % 2 == 0).Select(n => n * 10);\nConsole.WriteLine(string.Join(\",\", res));",
        "options": ["10,30,50", "20,40", "2,4", "20,40,50"],
        "correct_indices": [1],
        "explanation": "Where filters even numbers (2, 4), and Select multiplies each by 10 to produce 20,40."
    },
    {
        "id": "m-apt-1",
        "category": "Aptitude and Logical Reasoning",
        "difficulty": "Beginner",
        "qtype": "mcq",
        "question": "If 6 developers complete a sprint feature in 10 days, how many days will 12 developers take at the same rate?",
        "code": None,
        "options": ["3 days", "5 days", "6 days", "20 days"],
        "correct_indices": [1],
        "explanation": "Total effort = 6 × 10 = 60 person-days. With 12 developers: 60 / 12 = 5 days."
    },
    {
        "id": "m-hr-1",
        "category": "HR and Technical Fundamentals",
        "difficulty": "Beginner",
        "qtype": "mcq",
        "question": "What is the recommended structure for answering behavioral questions like 'Describe a challenge you solved'?",
        "code": None,
        "options": ["SOLID", "STAR (Situation, Task, Action, Result)", "ACID", "REST"],
        "correct_indices": [1],
        "explanation": "The STAR method gives interviewers a clear, concise narrative of the context, your specific action, and the outcome."
    }
]
