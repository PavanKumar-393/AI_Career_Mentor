from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from collections import Counter

from careers.models import CareerSkill, SkillQuestion


QUESTIONS = [
    # We will add the remaining 33 skills here.

    # =========================
    # REACT - BEGINNER (15)
    # =========================
    {
        "skill": "React", "level": "beginner",
        "question": "What is React primarily used for?",
        "options": ["Building user interfaces", "Managing databases", "Creating operating systems", "Configuring servers"],
        "correct_option": 0,
        "explanation": "React is a JavaScript library for building user interfaces."
    },
    {
        "skill": "React", "level": "beginner",
        "question": "Who originally developed React?",
        "options": ["Google", "Facebook (now Meta)", "Microsoft", "Amazon"],
        "correct_option": 1,
        "explanation": "React was originally developed at Facebook."
    },
    {
        "skill": "React", "level": "beginner",
        "question": "Which syntax allows HTML-like markup inside JavaScript?",
        "options": ["SQL", "JSX", "XML Schema", "Markdown"],
        "correct_option": 1,
        "explanation": "JSX allows developers to write HTML-like syntax in JavaScript."
    },
    {
        "skill": "React", "level": "beginner",
        "question": "What is a React component?",
        "options": ["A reusable piece of UI", "A database table", "A CSS property", "A browser extension"],
        "correct_option": 0,
        "explanation": "Components are reusable building blocks of React interfaces."
    },
    {
        "skill": "React", "level": "beginner",
        "question": "Which function is commonly used to create a React element?",
        "options": ["React.createElement()", "React.makePage()", "React.build()", "React.renderHTML()"],
        "correct_option": 0,
        "explanation": "React.createElement() creates a React element."
    },
    {
        "skill": "React", "level": "beginner",
        "question": "Which hook is used to add state to a functional component?",
        "options": ["useEffect", "useState", "useContext", "useRef"],
        "correct_option": 1,
        "explanation": "useState lets functional components manage state."
    },
    {
        "skill": "React", "level": "beginner",
        "question": "How are properties passed from a parent component to a child?",
        "options": ["Through props", "Through SQL", "Through CSS", "Through DOM events only"],
        "correct_option": 0,
        "explanation": "Props pass data from parent components to child components."
    },
    {
        "skill": "React", "level": "beginner",
        "question": "Which method can render a list of items in JSX?",
        "options": ["map()", "filterHTML()", "renderList()", "forEachHTML()"],
        "correct_option": 0,
        "explanation": "The map() method transforms an array into an array of React elements."
    },
    {
        "skill": "React", "level": "beginner",
        "question": "Which attribute helps React identify elements in a rendered list?",
        "options": ["id", "key", "indexName", "class"],
        "correct_option": 1,
        "explanation": "The key prop helps React identify list items between renders."
    },
    {
        "skill": "React", "level": "beginner",
        "question": "Which syntax is used to embed a JavaScript expression inside JSX?",
        "options": ["<% %>", "{{ }}", "{ }", "[[ ]]"],
        "correct_option": 2,
        "explanation": "Curly braces allow JavaScript expressions inside JSX."
    },
    {
        "skill": "React", "level": "beginner",
        "question": "Which hook is commonly used to perform side effects?",
        "options": ["useState", "useEffect", "useMemo", "useId"],
        "correct_option": 1,
        "explanation": "useEffect is used for side effects such as fetching data and subscriptions."
    },
    {
        "skill": "React", "level": "beginner",
        "question": "What does the default export allow in a JavaScript module?",
        "options": ["Exporting one default value", "Creating a database", "Styling a component", "Starting a server"],
        "correct_option": 0,
        "explanation": "A module can have one default export that can be imported using any valid local name."
    },
    {
        "skill": "React", "level": "beginner",
        "question": "Which React feature allows conditional rendering?",
        "options": ["JavaScript conditions", "SQL queries", "CSS comments", "HTML metadata"],
        "correct_option": 0,
        "explanation": "JavaScript conditions such as if statements and ternary expressions control rendering."
    },
    {
        "skill": "React", "level": "beginner",
        "question": "What does React use to describe the desired UI?",
        "options": ["Components and elements", "Database schemas", "Server logs", "Operating system files"],
        "correct_option": 0,
        "explanation": "React elements and components describe what the UI should display."
    },
    {
        "skill": "React", "level": "beginner",
        "question": "Which package provides browser-specific DOM rendering APIs for React?",
        "options": ["react-router", "react-dom", "axios", "redux"],
        "correct_option": 1,
        "explanation": "react-dom provides React DOM APIs for browser environments."
    },

    # =========================
    # REACT - INTERMEDIATE (15)
    # =========================
    {
        "skill": "React", "level": "intermediate",
        "question": "What happens when a component's state is updated using its setter?",
        "options": ["The component is scheduled to render again", "The browser closes", "The component is deleted", "The database is updated automatically"],
        "correct_option": 0,
        "explanation": "A state update schedules React to render the component again when appropriate."
    },
    {
        "skill": "React", "level": "intermediate",
        "question": "Why should React state objects usually be updated immutably?",
        "options": ["To help React detect changes and preserve predictable updates", "To reduce HTML tags", "To disable rendering", "To create database indexes"],
        "correct_option": 0,
        "explanation": "Immutable updates create new references and help React reason about state changes."
    },
    {
        "skill": "React", "level": "intermediate",
        "question": "What is the purpose of the dependency array in useEffect?",
        "options": ["To control when an effect is re-synchronized", "To define CSS styles", "To register routes", "To create props"],
        "correct_option": 0,
        "explanation": "Dependencies determine when React should run an effect again."
    },
    {
        "skill": "React", "level": "intermediate",
        "question": "What does returning a function from useEffect commonly achieve?",
        "options": ["Effect cleanup", "Component export", "State initialization", "Route navigation"],
        "correct_option": 0,
        "explanation": "The returned cleanup function can remove subscriptions, timers, or event listeners."
    },
    {
        "skill": "React", "level": "intermediate",
        "question": "What is a controlled input in React?",
        "options": ["An input whose value is managed by React state", "An input styled only with CSS", "An input without an onChange handler", "An input stored only in a database"],
        "correct_option": 0,
        "explanation": "A controlled input receives its value from state and updates through an event handler."
    },
    {
        "skill": "React", "level": "intermediate",
        "question": "What is the main purpose of useContext?",
        "options": ["To read values from a context", "To create CSS modules", "To fetch API data automatically", "To replace all component state"],
        "correct_option": 0,
        "explanation": "useContext reads and subscribes to a context value."
    },
    {
        "skill": "React", "level": "intermediate",
        "question": "What does React.memo help optimize?",
        "options": ["Unnecessary component re-renders when props are unchanged", "Database queries", "Network speed", "CSS compilation"],
        "correct_option": 0,
        "explanation": "React.memo can skip rendering a component when its props are unchanged."
    },
    {
        "skill": "React", "level": "intermediate",
        "question": "What is the purpose of useRef?",
        "options": ["To hold a mutable value or reference a DOM element", "To update state automatically", "To define component props", "To create routes"],
        "correct_option": 0,
        "explanation": "useRef stores a mutable value that persists across renders without triggering a render when changed."
    },
    {
        "skill": "React", "level": "intermediate",
        "question": "What does lifting state up mean?",
        "options": ["Moving shared state to a common parent", "Moving state into CSS", "Deleting child components", "Moving state to the browser database"],
        "correct_option": 0,
        "explanation": "Lifting state up lets sibling components share state through their common parent."
    },
    {
        "skill": "React", "level": "intermediate",
        "question": "What is a fragment in React?",
        "options": ["A way to group elements without adding an extra DOM node", "A database record", "A routing library", "A CSS animation"],
        "correct_option": 0,
        "explanation": "React fragments group multiple elements without introducing an additional DOM element."
    },
    {
        "skill": "React", "level": "intermediate",
        "question": "What does the functional updater form of setState help with?",
        "options": ["Calculating new state from the previous state", "Creating component styles", "Registering event listeners", "Loading images"],
        "correct_option": 0,
        "explanation": "A functional updater receives the previous state and is useful when updates depend on it."
    },
    {
        "skill": "React", "level": "intermediate",
        "question": "What is the purpose of useMemo?",
        "options": ["To cache a calculated value between renders", "To create a new DOM element", "To handle form submission automatically", "To store data permanently"],
        "correct_option": 0,
        "explanation": "useMemo caches the result of a calculation until its dependencies change."
    },
    {
        "skill": "React", "level": "intermediate",
        "question": "What is the purpose of useCallback?",
        "options": ["To cache a function definition between renders", "To execute an API request automatically", "To create a context provider", "To update the DOM directly"],
        "correct_option": 0,
        "explanation": "useCallback returns a cached function while its dependencies remain unchanged."
    },
    {
        "skill": "React", "level": "intermediate",
        "question": "What does event.preventDefault() do in a React event handler?",
        "options": ["Prevents the browser's default action", "Stops every React render", "Deletes the event", "Removes the component"],
        "correct_option": 0,
        "explanation": "preventDefault prevents the browser's default behavior for an event."
    },
    {
        "skill": "React", "level": "intermediate",
        "question": "What is the purpose of an error boundary?",
        "options": ["To catch rendering errors in descendant components", "To validate every API response", "To prevent all JavaScript errors", "To manage database transactions"],
        "correct_option": 0,
        "explanation": "Error boundaries catch errors during rendering and lifecycle work in descendant components."
    },

    # =========================
    # REACT - ADVANCED (15)
    # =========================
    {
        "skill": "React", "level": "advanced",
        "question": "What is reconciliation in React?",
        "options": ["The process of comparing UI trees to determine necessary updates", "A method of database normalization", "A CSS optimization technique", "A routing protocol"],
        "correct_option": 0,
        "explanation": "Reconciliation compares the previous and next element trees to determine updates."
    },
    {
        "skill": "React", "level": "advanced",
        "question": "Why are stable keys important when rendering dynamic lists?",
        "options": ["They help React preserve the identity of list items", "They encrypt component data", "They prevent all rendering", "They automatically sort the list"],
        "correct_option": 0,
        "explanation": "Stable keys help React match items correctly when lists change."
    },
    {
        "skill": "React", "level": "advanced",
        "question": "What problem can an unstable key such as a random value cause?",
        "options": ["Unnecessary remounting and loss of component state", "Automatic database deletion", "CSS specificity changes", "Permanent browser caching"],
        "correct_option": 0,
        "explanation": "Changing keys makes React treat elements as different components, potentially remounting them."
    },
    {
        "skill": "React", "level": "advanced",
        "question": "What is the primary purpose of React.lazy?",
        "options": ["To load a component lazily using dynamic imports", "To update state asynchronously", "To cache API responses permanently", "To replace JSX"],
        "correct_option": 0,
        "explanation": "React.lazy enables component code to be loaded on demand."
    },
    {
        "skill": "React", "level": "advanced",
        "question": "Which component is commonly used with React.lazy to handle loading states?",
        "options": ["StrictMode", "Suspense", "Fragment", "Profiler"],
        "correct_option": 1,
        "explanation": "Suspense can display a fallback while lazy-loaded code is loading."
    },
    {
        "skill": "React", "level": "advanced",
        "question": "What is the purpose of useTransition?",
        "options": ["To mark certain state updates as non-urgent", "To create CSS transitions", "To replace useState", "To handle HTTP redirects"],
        "correct_option": 0,
        "explanation": "useTransition lets React prioritize urgent updates over non-urgent transition updates."
    },
    {
        "skill": "React", "level": "advanced",
        "question": "What does useDeferredValue help with?",
        "options": ["Deferring an update to a value so less urgent rendering can lag behind", "Persisting data to a database", "Cancelling every network request", "Creating component references"],
        "correct_option": 0,
        "explanation": "useDeferredValue allows part of the UI to update at a lower priority."
    },
    {
        "skill": "React", "level": "advanced",
        "question": "What is hydration in React?",
        "options": ["Attaching React behavior to server-rendered HTML", "Deleting server-rendered HTML", "Compressing JavaScript files", "Converting CSS into JSX"],
        "correct_option": 0,
        "explanation": "Hydration attaches React's event handling and behavior to existing server-rendered markup."
    },
    {
        "skill": "React", "level": "advanced",
        "question": "What is a common consequence of a hydration mismatch?",
        "options": ["The server and client rendered different initial markup", "The database connection is closed", "All CSS files are removed", "The browser cache is cleared"],
        "correct_option": 0,
        "explanation": "Hydration mismatches occur when the client output does not match the server-rendered HTML."
    },
    {
        "skill": "React", "level": "advanced",
        "question": "What is the purpose of useSyncExternalStore?",
        "options": ["To subscribe to an external store safely", "To synchronize CSS files", "To create API endpoints", "To manage component routes"],
        "correct_option": 0,
        "explanation": "useSyncExternalStore provides a supported way to subscribe to external stores."
    },
    {
        "skill": "React", "level": "advanced",
        "question": "What is the purpose of useImperativeHandle?",
        "options": ["To customize the value exposed through a ref", "To automatically memoize every component", "To define application routes", "To create a state reducer"],
        "correct_option": 0,
        "explanation": "useImperativeHandle customizes the handle exposed to a parent through a ref."
    },
    {
        "skill": "React", "level": "advanced",
        "question": "What is the main role of React.StrictMode during development?",
        "options": ["To help identify potential problems in the application", "To minify production code", "To disable hooks", "To prevent all component re-renders"],
        "correct_option": 0,
        "explanation": "StrictMode enables additional development checks to identify unsafe patterns and potential bugs."
    },
    {
        "skill": "React", "level": "advanced",
        "question": "What does React's Profiler API help measure?",
        "options": ["Rendering performance of a component tree", "Database query execution plans", "Network bandwidth", "CSS file size"],
        "correct_option": 0,
        "explanation": "Profiler provides information about rendering performance."
    },
    {
        "skill": "React", "level": "advanced",
        "question": "Why should side effects generally not run directly during component rendering?",
        "options": ["Rendering should remain pure and may be repeated", "React cannot use JavaScript", "JSX does not support functions", "Components cannot access state"],
        "correct_option": 0,
        "explanation": "React may render components multiple times, so side effects belong in appropriate effects or event handlers."
    },
    {
        "skill": "React", "level": "advanced",
        "question": "What is the purpose of useReducer in complex state management?",
        "options": ["To manage state through a reducer function and dispatched actions", "To replace all React components", "To automatically synchronize with a database", "To render HTML without JSX"],
        "correct_option": 0,
        "explanation": "useReducer centralizes state transitions in a reducer that responds to dispatched actions."
    },



    # =========================
    # NODE.JS - BEGINNER (15)
    # =========================
    {
        "skill": "Node.js", "level": "beginner",
        "question": "What is Node.js?",
        "options": ["A JavaScript runtime environment", "A database system", "A CSS framework", "A web browser"],
        "correct_option": 0,
        "explanation": "Node.js is a JavaScript runtime that allows JavaScript to run outside the browser."
    },
    {
        "skill": "Node.js", "level": "beginner",
        "question": "Which JavaScript engine does Node.js use?",
        "options": ["SpiderMonkey", "V8", "JavaScriptCore", "Chakra"],
        "correct_option": 1,
        "explanation": "Node.js uses Google's V8 JavaScript engine."
    },
    {
        "skill": "Node.js", "level": "beginner",
        "question": "Which command checks the installed Node.js version?",
        "options": ["node --version", "npm --version", "node --install", "version node"],
        "correct_option": 0,
        "explanation": "The node --version command displays the installed Node.js version."
    },
    {
        "skill": "Node.js", "level": "beginner",
        "question": "What is npm primarily used for?",
        "options": ["Managing JavaScript packages", "Designing web pages", "Managing operating systems", "Creating database tables"],
        "correct_option": 0,
        "explanation": "npm is a package manager commonly used to install and manage Node.js dependencies."
    },
    {
        "skill": "Node.js", "level": "beginner",
        "question": "Which file commonly stores Node.js project metadata and dependencies?",
        "options": ["index.html", "package.json", "styles.css", "config.xml"],
        "correct_option": 1,
        "explanation": "package.json stores project metadata, scripts, and dependency declarations."
    },
    {
        "skill": "Node.js", "level": "beginner",
        "question": "Which global object provides access to environment variables?",
        "options": ["process", "window", "document", "navigator"],
        "correct_option": 0,
        "explanation": "Node.js exposes environment variables through process.env."
    },
    {
        "skill": "Node.js", "level": "beginner",
        "question": "Which module is used to work with file paths?",
        "options": ["http", "path", "events", "os"],
        "correct_option": 1,
        "explanation": "The built-in path module provides utilities for working with file and directory paths."
    },
    {
        "skill": "Node.js", "level": "beginner",
        "question": "Which built-in module provides file system operations?",
        "options": ["fs", "url", "crypto", "net"],
        "correct_option": 0,
        "explanation": "The fs module provides APIs for reading, writing, and managing files."
    },
    {
        "skill": "Node.js", "level": "beginner",
        "question": "Which method is commonly used to create an HTTP server with Node.js?",
        "options": ["http.createServer()", "http.makeServer()", "server.create()", "node.listen()"],
        "correct_option": 0,
        "explanation": "The http.createServer() method creates an HTTP server."
    },
    {
        "skill": "Node.js", "level": "beginner",
        "question": "Which command runs a JavaScript file using Node.js?",
        "options": ["npm file.js", "node file.js", "run file.js", "javascript file.js"],
        "correct_option": 1,
        "explanation": "The node command executes a JavaScript file."
    },
    {
        "skill": "Node.js", "level": "beginner",
        "question": "What does module.exports do in CommonJS?",
        "options": ["Exports values from a module", "Installs dependencies", "Starts an HTTP server", "Deletes a module"],
        "correct_option": 0,
        "explanation": "module.exports defines the value that a CommonJS module exposes to other modules."
    },
    {
        "skill": "Node.js", "level": "beginner",
        "question": "Which CommonJS function imports another module?",
        "options": ["include()", "require()", "importFile()", "loadModule()"],
        "correct_option": 1,
        "explanation": "require() loads modules using the CommonJS module system."
    },
    {
        "skill": "Node.js", "level": "beginner",
        "question": "Which method starts listening for connections on an HTTP server?",
        "options": ["start()", "listen()", "connect()", "open()"],
        "correct_option": 1,
        "explanation": "The listen() method starts the server and waits for incoming connections."
    },
    {
        "skill": "Node.js", "level": "beginner",
        "question": "Which object provides information about the current Node.js process?",
        "options": ["process", "window", "screen", "document"],
        "correct_option": 0,
        "explanation": "The process object provides information and control over the current Node.js process."
    },
    {
        "skill": "Node.js", "level": "beginner",
        "question": "Which built-in module provides operating system information?",
        "options": ["os", "http", "events", "stream"],
        "correct_option": 0,
        "explanation": "The os module provides information about the operating system."
    },

    # =========================
    # NODE.JS - INTERMEDIATE (15)
    # =========================
    {
        "skill": "Node.js", "level": "intermediate",
        "question": "What is the Node.js event loop responsible for?",
        "options": ["Coordinating asynchronous callbacks", "Compiling CSS", "Creating database schemas", "Managing HTML elements"],
        "correct_option": 0,
        "explanation": "The event loop coordinates asynchronous operations and callback execution."
    },
    {
        "skill": "Node.js", "level": "intermediate",
        "question": "What does non-blocking I/O mean in Node.js?",
        "options": ["I/O operations can proceed without blocking the main JavaScript execution", "All operations execute in separate browsers", "Files cannot be accessed", "Every request must wait for the previous request"],
        "correct_option": 0,
        "explanation": "Non-blocking I/O allows the program to continue while an I/O operation completes."
    },
    {
        "skill": "Node.js", "level": "intermediate",
        "question": "Which API is commonly used to work with asynchronous operations?",
        "options": ["Promises", "CSS selectors", "HTML attributes", "SQL constraints"],
        "correct_option": 0,
        "explanation": "Promises represent the eventual completion or failure of asynchronous operations."
    },
    {
        "skill": "Node.js", "level": "intermediate",
        "question": "What does async/await make easier?",
        "options": ["Writing promise-based asynchronous code", "Creating CSS animations", "Defining database indexes", "Managing browser cookies only"],
        "correct_option": 0,
        "explanation": "async/await provides syntax for writing asynchronous promise-based code in a sequential style."
    },
    {
        "skill": "Node.js", "level": "intermediate",
        "question": "What is the purpose of the EventEmitter class?",
        "options": ["Implementing event-based communication", "Creating database tables", "Rendering React components", "Encrypting every HTTP request"],
        "correct_option": 0,
        "explanation": "EventEmitter allows objects to emit named events and register listeners."
    },
    {
        "skill": "Node.js", "level": "intermediate",
        "question": "Which method registers a listener for an event?",
        "options": ["emit()", "on()", "removeAll()", "send()"],
        "correct_option": 1,
        "explanation": "The on() method registers a listener for a specified event."
    },
    {
        "skill": "Node.js", "level": "intermediate",
        "question": "What is middleware commonly used for in Express applications?",
        "options": ["Processing requests and responses in the request pipeline", "Compiling JavaScript", "Creating operating system processes", "Replacing the HTTP protocol"],
        "correct_option": 0,
        "explanation": "Middleware functions can inspect requests, modify responses, and pass control to the next handler."
    },
    {
        "skill": "Node.js", "level": "intermediate",
        "question": "What does the next() function commonly do in Express middleware?",
        "options": ["Passes control to the next middleware or handler", "Restarts the server", "Deletes the request", "Closes the database"],
        "correct_option": 0,
        "explanation": "next() passes control to the next middleware function in the chain."
    },
    {
        "skill": "Node.js", "level": "intermediate",
        "question": "Which HTTP method is commonly used to retrieve resources?",
        "options": ["POST", "GET", "PATCH", "DELETE"],
        "correct_option": 1,
        "explanation": "GET is used to retrieve a representation of a resource."
    },
    {
        "skill": "Node.js", "level": "intermediate",
        "question": "What is the purpose of express.json()?",
        "options": ["Parsing incoming JSON request bodies", "Encrypting JSON responses", "Creating JSON files automatically", "Validating database schemas"],
        "correct_option": 0,
        "explanation": "express.json() parses incoming requests with JSON payloads."
    },
    {
        "skill": "Node.js", "level": "intermediate",
        "question": "Which object represents incoming HTTP request information in an Express handler?",
        "options": ["req", "res", "app", "next"],
        "correct_option": 0,
        "explanation": "The req object contains request information such as parameters, headers, and body."
    },
    {
        "skill": "Node.js", "level": "intermediate",
        "question": "Which object is used to send an HTTP response in Express?",
        "options": ["req", "res", "router", "process"],
        "correct_option": 1,
        "explanation": "The res object provides methods for sending responses to clients."
    },
    {
        "skill": "Node.js", "level": "intermediate",
        "question": "What is the purpose of the Buffer class?",
        "options": ["Working with binary data", "Managing application routes", "Creating CSS files", "Scheduling browser animations"],
        "correct_option": 0,
        "explanation": "Buffer provides a way to work with sequences of bytes."
    },
    {
        "skill": "Node.js", "level": "intermediate",
        "question": "What is a readable stream used for?",
        "options": ["Consuming data from a source in chunks", "Sending email messages", "Creating database tables", "Defining HTTP routes"],
        "correct_option": 0,
        "explanation": "Readable streams allow data to be consumed incrementally from a source."
    },
    {
        "skill": "Node.js", "level": "intermediate",
        "question": "What is the purpose of package-lock.json?",
        "options": ["Recording the resolved dependency tree for reproducible installations", "Storing application passwords", "Defining HTTP routes", "Replacing package.json"],
        "correct_option": 0,
        "explanation": "package-lock.json records exact dependency resolutions to support consistent installations."
    },

    # =========================
    # NODE.JS - ADVANCED (15)
    # =========================
    {
        "skill": "Node.js", "level": "advanced",
        "question": "Which event loop phase processes callbacks from completed close events?",
        "options": ["Timers", "Poll", "Close callbacks", "Check"],
        "correct_option": 2,
        "explanation": "The close callbacks phase handles certain close events, such as socket closure."
    },
    {
        "skill": "Node.js", "level": "advanced",
        "question": "What is the purpose of setImmediate()?",
        "options": ["Scheduling a callback for the check phase of the event loop", "Running a callback before the current statement", "Creating a new operating system", "Blocking all asynchronous tasks"],
        "correct_option": 0,
        "explanation": "setImmediate() schedules a callback to execute in the check phase."
    },
    {
        "skill": "Node.js", "level": "advanced",
        "question": "What is the primary purpose of worker_threads?",
        "options": ["Running JavaScript in parallel threads for CPU-intensive work", "Managing HTTP cookies", "Creating CSS stylesheets", "Replacing npm"],
        "correct_option": 0,
        "explanation": "Worker threads allow CPU-intensive JavaScript work to run in separate threads."
    },
    {
        "skill": "Node.js", "level": "advanced",
        "question": "What is the purpose of the cluster module?",
        "options": ["Creating multiple Node.js processes that can share server ports", "Creating database clusters automatically", "Managing browser tabs", "Combining CSS files"],
        "correct_option": 0,
        "explanation": "The cluster module can create child processes that share server ports."
    },
    {
        "skill": "Node.js", "level": "advanced",
        "question": "What does backpressure mean in stream processing?",
        "options": ["A mechanism to prevent a fast producer from overwhelming a slower consumer", "A method of encrypting stream data", "A way to reverse file contents", "A database rollback operation"],
        "correct_option": 0,
        "explanation": "Backpressure coordinates data flow when the consumer cannot process data as quickly as the producer."
    },
    {
        "skill": "Node.js", "level": "advanced",
        "question": "Which method is commonly used to connect a readable stream to a writable stream?",
        "options": ["pipe()", "join()", "mergeHTML()", "attach()"],
        "correct_option": 0,
        "explanation": "pipe() connects a readable stream to a writable stream and manages data flow."
    },
    {
        "skill": "Node.js", "level": "advanced",
        "question": "What is the purpose of AsyncLocalStorage?",
        "options": ["Maintaining asynchronous context across callbacks and promise chains", "Storing data permanently in files", "Creating worker processes", "Compiling TypeScript"],
        "correct_option": 0,
        "explanation": "AsyncLocalStorage allows context to be maintained across asynchronous operations."
    },
    {
        "skill": "Node.js", "level": "advanced",
        "question": "What does the Node.js --inspect option enable?",
        "options": ["Debugging through the Inspector protocol", "Automatic production deployment", "Database migration", "Package publishing"],
        "correct_option": 0,
        "explanation": "The --inspect option enables the Node.js inspector for debugging and profiling."
    },
    {
        "skill": "Node.js", "level": "advanced",
        "question": "What is the purpose of AbortController in Node.js?",
        "options": ["Providing a signal to cancel supported asynchronous operations", "Restarting the operating system", "Creating HTTP servers", "Managing npm packages"],
        "correct_option": 0,
        "explanation": "AbortController can signal cancellation to APIs that support AbortSignal."
    },
    {
        "skill": "Node.js", "level": "advanced",
        "question": "What is the difference between CommonJS and ECMAScript modules?",
        "options": ["They use different module systems and syntax", "One is a database and the other is a framework", "CommonJS only works with CSS", "There is no difference"],
        "correct_option": 0,
        "explanation": "CommonJS typically uses require and module.exports, while ECMAScript modules use import and export."
    },
    {
        "skill": "Node.js", "level": "advanced",
        "question": "What does the --max-old-space-size option configure?",
        "options": ["The maximum size of V8's old memory space in MB", "The maximum HTTP response time", "The number of worker threads", "The maximum file path length"],
        "correct_option": 0,
        "explanation": "This option configures the maximum size of V8's old space in megabytes."
    },
    {
        "skill": "Node.js", "level": "advanced",
        "question": "What is the purpose of the vm module?",
        "options": ["Compiling and running code within V8 virtual machine contexts", "Creating virtual machines for cloud hosting", "Managing database connections", "Building user interfaces"],
        "correct_option": 0,
        "explanation": "The vm module provides APIs for compiling and running code in V8 contexts; it is not a security boundary."
    },
    {
        "skill": "Node.js", "level": "advanced",
        "question": "Why should unhandled promise rejections be handled deliberately?",
        "options": ["To avoid silently missed failures and manage application error behavior", "To increase CSS specificity", "To prevent all garbage collection", "To automatically retry every request"],
        "correct_option": 0,
        "explanation": "Unhandled rejections can indicate failures that need explicit logging and error handling."
    },
    {
        "skill": "Node.js", "level": "advanced",
        "question": "What is the purpose of the diagnostics_channel module?",
        "options": ["Publishing and subscribing to diagnostic messages", "Managing database tables", "Creating frontend components", "Encrypting environment variables"],
        "correct_option": 0,
        "explanation": "diagnostics_channel provides named channels for diagnostic message publication and subscription."
    },
    {
        "skill": "Node.js", "level": "advanced",
        "question": "What is the main benefit of using the Node.js test runner?",
        "options": ["Running automated tests using a built-in testing API", "Automatically deploying applications", "Managing SQL transactions", "Rendering React components"],
        "correct_option": 0,
        "explanation": "The built-in node:test module provides functionality for writing and running automated tests."
    },



    # REST APIs - Beginner (15)

    {
        "skill": "REST APIs",
        "level": "beginner",
        "question": "What does REST stand for?",
        "options": ["Representational State Transfer", "Remote Execution State Transfer", "Reliable Server Transfer", "Resource Execution Standard"],
        "correct_option": "A",
        "explanation": "REST stands for Representational State Transfer, an architectural style for distributed systems."
    },
    {
        "skill": "REST APIs",
        "level": "beginner",
        "question": "Which HTTP method is commonly used to retrieve a resource?",
        "options": ["POST", "GET", "DELETE", "PATCH"],
        "correct_option": "B",
        "explanation": "GET retrieves a representation of a resource from the server."
    },
    {
        "skill": "REST APIs",
        "level": "beginner",
        "question": "Which HTTP method is commonly used to create a new resource?",
        "options": ["GET", "HEAD", "POST", "OPTIONS"],
        "correct_option": "C",
        "explanation": "POST is commonly used to submit data that creates a resource."
    },
    {
        "skill": "REST APIs",
        "level": "beginner",
        "question": "What does HTTP status code 200 indicate?",
        "options": ["Not Found", "Created", "Server Error", "OK"],
        "correct_option": "D",
        "explanation": "HTTP 200 OK indicates that the request succeeded."
    },
    {
        "skill": "REST APIs",
        "level": "beginner",
        "question": "Which status code usually indicates that a resource was successfully created?",
        "options": ["201", "400", "404", "500"],
        "correct_option": "A",
        "explanation": "HTTP 201 Created indicates that the request successfully created a resource."
    },
    {
        "skill": "REST APIs",
        "level": "beginner",
        "question": "Which HTTP method is commonly used to remove a resource?",
        "options": ["GET", "DELETE", "PUT", "TRACE"],
        "correct_option": "B",
        "explanation": "DELETE requests removal of the specified resource."
    },
    {
        "skill": "REST APIs",
        "level": "beginner",
        "question": "Which format is commonly used to exchange data in REST APIs?",
        "options": ["MP3", "PNG", "JSON", "EXE"],
        "correct_option": "C",
        "explanation": "JSON is a widely used lightweight data-interchange format for REST APIs."
    },
    {
        "skill": "REST APIs",
        "level": "beginner",
        "question": "What does HTTP status code 404 mean?",
        "options": ["Request Successful", "Unauthorized", "Server Error", "Not Found"],
        "correct_option": "D",
        "explanation": "HTTP 404 Not Found means the requested resource could not be found."
    },
    {
        "skill": "REST APIs",
        "level": "beginner",
        "question": "Where is the URL of a REST resource specified?",
        "options": ["In the request URL", "Only in the response body", "In the server log", "In the database password"],
        "correct_option": "A",
        "explanation": "The request URL identifies the resource or endpoint being accessed."
    },
    {
        "skill": "REST APIs",
        "level": "beginner",
        "question": "Which HTTP header commonly indicates that the request body contains JSON?",
        "options": ["Authorization", "Content-Type", "User-Agent", "Cache-Control"],
        "correct_option": "B",
        "explanation": "Content-Type: application/json identifies the request body as JSON."
    },
    {
        "skill": "REST APIs",
        "level": "beginner",
        "question": "What does HTTP status code 401 generally indicate?",
        "options": ["Resource Created", "Bad Gateway", "Authentication Required", "Request Successful"],
        "correct_option": "C",
        "explanation": "HTTP 401 Unauthorized indicates that valid authentication credentials are missing or invalid."
    },
    {
        "skill": "REST APIs",
        "level": "beginner",
        "question": "What is an API endpoint?",
        "options": ["A database backup", "A programming language", "A network cable", "A specific URL where an API resource or operation can be accessed"],
        "correct_option": "D",
        "explanation": "An endpoint is a URL through which a client accesses an API resource or operation."
    },
    {
        "skill": "REST APIs",
        "level": "beginner",
        "question": "Which HTTP method is generally used to replace an entire resource?",
        "options": ["PUT", "GET", "HEAD", "OPTIONS"],
        "correct_option": "A",
        "explanation": "PUT is generally used to create or replace the target resource with the supplied representation."
    },
    {
        "skill": "REST APIs",
        "level": "beginner",
        "question": "What does HTTP status code 500 represent?",
        "options": ["Bad Request", "Internal Server Error", "Not Found", "Created"],
        "correct_option": "B",
        "explanation": "HTTP 500 indicates an unexpected error occurred on the server."
    },
    {
        "skill": "REST APIs",
        "level": "beginner",
        "question": "What is the main purpose of an API response?",
        "options": ["To compile the client", "To install software", "To return the result of a request to the client", "To create a browser window"],
        "correct_option": "C",
        "explanation": "An API response communicates the outcome and any returned data to the client."
    },

    # REST APIs - Intermediate (15)

    {
        "skill": "REST APIs",
        "level": "intermediate",
        "question": "Which HTTP method is generally considered idempotent?",
        "options": ["POST", "PATCH", "CONNECT", "PUT"],
        "correct_option": "D",
        "explanation": "Repeated identical PUT requests have the same intended effect as making the request once."
    },
    {
        "skill": "REST APIs",
        "level": "intermediate",
        "question": "What does idempotency mean in HTTP?",
        "options": ["Repeating a request has the same intended server effect as performing it once", "Every request creates a new resource", "Requests must always return JSON", "The server never changes data"],
        "correct_option": "A",
        "explanation": "An idempotent operation has the same intended effect when repeated with the same input."
    },
    {
        "skill": "REST APIs",
        "level": "intermediate",
        "question": "Which status code is appropriate when a request is valid but the user lacks permission?",
        "options": ["200", "403", "201", "301"],
        "correct_option": "B",
        "explanation": "HTTP 403 Forbidden means the server understood the request but refuses authorization."
    },
    {
        "skill": "REST APIs",
        "level": "intermediate",
        "question": "What is the purpose of pagination in an API?",
        "options": ["Encrypting responses", "Deleting old resources", "Returning large result sets in manageable sections", "Authenticating administrators"],
        "correct_option": "C",
        "explanation": "Pagination divides large collections into smaller pages to improve performance and usability."
    },
    {
        "skill": "REST APIs",
        "level": "intermediate",
        "question": "Which HTTP header commonly carries a bearer access token?",
        "options": ["Accept", "Location", "ETag", "Authorization"],
        "correct_option": "D",
        "explanation": "The Authorization header commonly carries credentials such as Bearer tokens."
    },
    {
        "skill": "REST APIs",
        "level": "intermediate",
        "question": "What is the purpose of the PATCH method?",
        "options": ["Partially modify a resource", "Retrieve all resources", "Delete a server", "Establish a TCP connection"],
        "correct_option": "A",
        "explanation": "PATCH applies partial modifications to a resource."
    },
    {
        "skill": "REST APIs",
        "level": "intermediate",
        "question": "What does the Accept header communicate?",
        "options": ["The client's password", "The response media types the client can process", "The server's database type", "The request timeout"],
        "correct_option": "B",
        "explanation": "Accept communicates which response media types are acceptable to the client."
    },
    {
        "skill": "REST APIs",
        "level": "intermediate",
        "question": "Which status code indicates that a client has sent invalid request data?",
        "options": ["204", "302", "400", "503"],
        "correct_option": "C",
        "explanation": "HTTP 400 Bad Request indicates that the server cannot process the request due to a client-side problem."
    },
    {
        "skill": "REST APIs",
        "level": "intermediate",
        "question": "What is the purpose of CORS?",
        "options": ["Compressing database tables", "Creating API tokens", "Scheduling background jobs", "Controlling cross-origin browser requests"],
        "correct_option": "D",
        "explanation": "Cross-Origin Resource Sharing defines how browsers allow web pages to access resources from different origins."
    },
    {
        "skill": "REST APIs",
        "level": "intermediate",
        "question": "Which status code is commonly returned when a successful request has no response body?",
        "options": ["204", "404", "401", "502"],
        "correct_option": "A",
        "explanation": "HTTP 204 No Content indicates success without a response body."
    },
    {
        "skill": "REST APIs",
        "level": "intermediate",
        "question": "What is the purpose of an ETag response header?",
        "options": ["To identify the logged-in user", "To provide a resource representation validator", "To specify the server password", "To define the API programming language"],
        "correct_option": "B",
        "explanation": "ETag provides a validator that can help clients perform conditional requests and cache validation."
    },
    {
        "skill": "REST APIs",
        "level": "intermediate",
        "question": "Which HTTP header can be used for conditional requests based on a previous modification date?",
        "options": ["Content-Length", "Host", "If-Modified-Since", "Origin"],
        "correct_option": "C",
        "explanation": "If-Modified-Since allows a client to request a resource only if it has changed since the specified date."
    },
    {
        "skill": "REST APIs",
        "level": "intermediate",
        "question": "Why should an API validate incoming request data?",
        "options": ["To increase image resolution", "To disable HTTP methods", "To avoid using status codes", "To reject invalid or unsafe input before processing"],
        "correct_option": "D",
        "explanation": "Input validation helps maintain data integrity and reduces security and processing risks."
    },
    {
        "skill": "REST APIs",
        "level": "intermediate",
        "question": "What is the primary purpose of API versioning?",
        "options": ["To introduce changes while maintaining compatibility for existing clients", "To increase the number of database tables", "To prevent all API errors", "To replace authentication"],
        "correct_option": "A",
        "explanation": "Versioning lets an API evolve while older clients can continue using supported versions."
    },
    {
        "skill": "REST APIs",
        "level": "intermediate",
        "question": "Which HTTP status code indicates that the server is temporarily unable to handle a request?",
        "options": ["201", "503", "202", "304"],
        "correct_option": "B",
        "explanation": "HTTP 503 Service Unavailable indicates temporary server unavailability, often due to overload or maintenance."
    },

    # REST APIs - Advanced (15)

    {
        "skill": "REST APIs",
        "level": "advanced",
        "question": "Which HTTP response header can advertise the methods supported by a resource?",
        "options": ["Content-Encoding", "Authorization", "Allow", "Referer"],
        "correct_option": "C",
        "explanation": "The Allow header lists the HTTP methods supported by the target resource."
    },
    {
        "skill": "REST APIs",
        "level": "advanced",
        "question": "What is the main purpose of the If-Match request header?",
        "options": ["To request compressed content", "To specify a response language", "To bypass authentication", "To perform a request only when the resource matches a supplied validator"],
        "correct_option": "D",
        "explanation": "If-Match supports conditional requests and can help prevent lost updates using entity tags."
    },
    {
        "skill": "REST APIs",
        "level": "advanced",
        "question": "Which status code is commonly used when a request fails because of a version conflict with the current resource state?",
        "options": ["409", "202", "204", "301"],
        "correct_option": "A",
        "explanation": "HTTP 409 Conflict indicates that the request conflicts with the current state of the resource."
    },
    {
        "skill": "REST APIs",
        "level": "advanced",
        "question": "What is the purpose of the 429 Too Many Requests status code?",
        "options": ["The resource was permanently removed", "The client has sent too many requests in a given period", "The server created a new resource", "The request body is missing JSON"],
        "correct_option": "B",
        "explanation": "HTTP 429 indicates rate limiting; the response may include Retry-After information."
    },
    {
        "skill": "REST APIs",
        "level": "advanced",
        "question": "Which HTTP header can tell a client how long to wait before retrying a request?",
        "options": ["Content-Type", "Vary", "Retry-After", "Accept"],
        "correct_option": "C",
        "explanation": "Retry-After can specify a delay or date before a client should retry."
    },
    {
        "skill": "REST APIs",
        "level": "advanced",
        "question": "What is the main benefit of using conditional requests with ETags?",
        "options": ["They eliminate the need for authentication", "They guarantee zero network latency", "They automatically encrypt every response", "They can reduce unnecessary data transfers and help prevent lost updates"],
        "correct_option": "D",
        "explanation": "Conditional requests support efficient cache validation and concurrency control."
    },
    {
        "skill": "REST APIs",
        "level": "advanced",
        "question": "What does the Vary response header help a cache determine?",
        "options": ["Which request headers affect the selected response representation", "Which database stores the resource", "Which user owns the server", "Which HTTP methods are forbidden"],
        "correct_option": "A",
        "explanation": "Vary identifies request headers that influence the response representation and therefore cache selection."
    },
    {
        "skill": "REST APIs",
        "level": "advanced",
        "question": "What is a key characteristic of the HTTP OPTIONS method?",
        "options": ["It always deletes the resource", "It can describe communication options for a target resource", "It creates a permanent redirect", "It replaces the request body"],
        "correct_option": "B",
        "explanation": "OPTIONS can be used to discover communication options supported by a resource, including supported methods."
    },
    {
        "skill": "REST APIs",
        "level": "advanced",
        "question": "Which status code indicates that a request has been accepted for processing but processing is not yet complete?",
        "options": ["201", "204", "202", "304"],
        "correct_option": "C",
        "explanation": "HTTP 202 Accepted indicates that processing has been accepted but may not have completed."
    },
    {
        "skill": "REST APIs",
        "level": "advanced",
        "question": "What is the purpose of the Location header in a 201 Created response?",
        "options": ["To identify the client's IP address", "To specify the request encoding", "To report a server error", "To identify the newly created resource"],
        "correct_option": "D",
        "explanation": "Location can provide the URI of the resource created by the request."
    },
    {
        "skill": "REST APIs",
        "level": "advanced",
        "question": "What is the purpose of HATEOAS in REST architecture?",
        "options": ["To provide links that guide clients through available resource actions", "To replace HTTP with FTP", "To store passwords in API responses", "To disable resource navigation"],
        "correct_option": "A",
        "explanation": "HATEOAS uses hypermedia links in responses to guide clients through application state transitions."
    },
    {
        "skill": "REST APIs",
        "level": "advanced",
        "question": "Which approach is most appropriate for preventing duplicate resource creation when clients retry requests?",
        "options": ["Always use a new random endpoint", "Use an idempotency key and enforce its uniqueness on the server", "Disable all response codes", "Remove request validation"],
        "correct_option": "B",
        "explanation": "An idempotency key allows the server to recognize retries and avoid repeating the same operation."
    },
    {
        "skill": "REST APIs",
        "level": "advanced",
        "question": "What does the Cache-Control directive no-store instruct caches to do?",
        "options": ["Cache the response forever", "Cache only images", "Not store the request or response", "Ignore authentication headers"],
        "correct_option": "C",
        "explanation": "The no-store directive instructs caches not to store any part of the request or response."
    },
    {
        "skill": "REST APIs",
        "level": "advanced",
        "question": "Which status code is appropriate when a request contains syntactically valid content but semantically invalid instructions?",
        "options": ["101", "206", "304", "422"],
        "correct_option": "D",
        "explanation": "HTTP 422 Unprocessable Content is used when the content type and syntax are understood but the instructions cannot be processed."
    },
    {
        "skill": "REST APIs",
        "level": "advanced",
        "question": "In HTTP content negotiation, what is the role of the Accept-Language header?",
        "options": ["It communicates the natural languages preferred by the client", "It specifies the server's programming language", "It defines the API version", "It sets the database locale permanently"],
        "correct_option": "A",
        "explanation": "Accept-Language communicates the client's language preferences for the response."
    },



]


class Command(BaseCommand):
    help = "Seed additional skill assessment questions"

    def handle(self, *args, **options):
        if not QUESTIONS:
            raise CommandError("No questions found in QUESTIONS.")

        counts = Counter(
            (item["skill"], item["level"])
            for item in QUESTIONS
        )

        for skill in set(item["skill"] for item in QUESTIONS):
            for level in ["beginner", "intermediate", "advanced"]:
                total = counts[(skill, level)]

                if total != 15:
                    raise CommandError(
                        f"{skill} ({level}) has {total} questions. Expected 15."
                    )

        created_count = 0

        with transaction.atomic():
            for item in QUESTIONS:
                skill = CareerSkill.objects.get(
                    name=item["skill"],
                    is_active=True
                )

                _, created = SkillQuestion.objects.get_or_create(
                    skill=item["skill"],
                    level=item["level"],
                    question=item["question"],
                    defaults={
                        "options": item["options"],
                        "correct_option": {
    "A": 1,
    "B": 2,
    "C": 3,
    "D": 4,
}.get(item["correct_option"], item["correct_option"]),
                        "explanation": item["explanation"],
                        "career_skill": skill,
                        "is_active": True,
                    }
                )

                if created:
                    created_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Additional questions seeded. {created_count} new questions added."
            )
        )