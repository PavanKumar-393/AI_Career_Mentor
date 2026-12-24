
from django.core.management.base import BaseCommand
from django.db import transaction
from django.db.models import Max

from learning.models import Lesson


JAVA_LESSONS = [
    # Java Fundamentals
    (
        'java',
        'Java Programming Fundamentals',
        'Learn Java syntax, variables, data types, operators and control flow.',
        ['Java']
    ),
    (
        'java',
        'Object-Oriented Programming in Java',
        'Understand classes, objects, inheritance, polymorphism, abstraction and encapsulation.',
        ['Java', 'OOP']
    ),
    (
        'java',
        'Java Constructors and Methods',
        'Work with constructors, method overloading, overriding and access modifiers.',
        ['Java', 'OOP']
    ),
    (
        'java',
        'Exception Handling in Java',
        'Handle checked exceptions, unchecked exceptions, try-catch and finally.',
        ['Java']
    ),
    (
        'java',
        'Java Collections Framework',
        'Understand List, Set, Map, ArrayList, HashSet and HashMap.',
        ['Java', 'Collections']
    ),
    (
        'java',
        'Java Generics and Streams',
        'Learn generic programming, lambda expressions and Stream API basics.',
        ['Java', 'Collections']
    ),

    # JDBC
    (
        'jdbc',
        'JDBC Fundamentals',
        'Understand JDBC architecture, drivers and database connectivity.',
        ['Java', 'JDBC', 'SQL']
    ),
    (
        'jdbc',
        'Database Operations Using JDBC',
        'Perform INSERT, SELECT, UPDATE and DELETE operations using JDBC.',
        ['Java', 'JDBC', 'SQL']
    ),
    (
        'jdbc',
        'PreparedStatement and Transactions',
        'Use PreparedStatement, transaction management and exception handling.',
        ['Java', 'JDBC', 'SQL']
    ),

    # SQL
    (
        'sql',
        'SQL Fundamentals for Java Developers',
        'Understand tables, keys, constraints and basic SQL queries.',
        ['SQL', 'MySQL']
    ),
    (
        'sql',
        'SQL Joins and Database Relationships',
        'Work with joins, relationships and relational database design.',
        ['SQL', 'MySQL']
    ),

    # Spring Boot and REST APIs
    (
        'spring',
        'Spring Framework Fundamentals',
        'Understand dependency injection, inversion of control and Spring architecture.',
        ['Java', 'Spring']
    ),
    (
        'spring',
        'Spring Boot Project Setup',
        'Create Spring Boot applications and understand project structure.',
        ['Java', 'Spring Boot']
    ),
    (
        'spring',
        'Spring Boot REST APIs',
        'Build REST endpoints using controllers, services and repositories.',
        ['Java', 'Spring Boot', 'REST API']
    ),
    (
        'spring',
        'Spring Data JPA and Hibernate',
        'Connect applications to databases using JPA and Hibernate.',
        ['Java', 'Spring Boot', 'SQL']
    ),
    (
        'spring',
        'Spring Security and Authentication',
        'Understand application security, authentication and authorization.',
        ['Java', 'Spring Boot', 'Security']
    ),

    # Frontend skills
    (
        'frontend',
        'JavaScript Fundamentals',
        'Learn variables, functions, arrays, objects and modern JavaScript.',
        ['JavaScript']
    ),
    (
        'frontend',
        'HTML and CSS Fundamentals',
        'Build structured web pages using HTML and style them using CSS.',
        ['HTML', 'CSS']
    ),
    (
        'frontend',
        'React Fundamentals',
        'Understand components, props, state and React hooks.',
        ['React', 'JavaScript']
    ),
    (
        'frontend',
        'Connecting React with Spring Boot APIs',
        'Integrate a React frontend with Spring Boot REST APIs.',
        ['React', 'JavaScript', 'Java', 'Spring Boot', 'REST API']
    ),

    # Projects
    (
        'projects',
        'Java Backend Project Architecture',
        'Plan a maintainable Java backend application.',
        ['Java', 'Spring Boot']
    ),
    (
        'projects',
        'Build a Java Full-stack Application',
        'Develop an application using Java, Spring Boot, React and SQL.',
        ['Java', 'Spring Boot', 'React', 'SQL']
    ),
    (
        'projects',
        'Testing and Deploying Java Applications',
        'Understand application testing, configuration and deployment.',
        ['Java', 'Spring Boot', 'Testing']
    ),

    # Career Preparation
    (
        'career',
        'Git and GitHub for Java Developers',
        'Manage Java projects using Git and GitHub.',
        ['Git', 'GitHub']
    ),
    (
        'career',
        'Data Structures and Algorithms in Java',
        'Practice arrays, strings, linked lists, stacks, queues and problem-solving.',
        ['Java', 'DSA']
    ),
    (
        'career',
        'Java Developer Interview Preparation',
        'Prepare for Java, OOP, JDBC, SQL and Spring Boot interviews.',
        ['Java', 'JDBC', 'SQL', 'Spring Boot']
    ),
]


class Command(BaseCommand):

    help = 'Add career-specific Java Developer lessons without modifying existing lessons.'

    @transaction.atomic
    def handle(self, *args, **options):

        created_count = 0

        last_order = (
            Lesson.objects.aggregate(max_order=Max('order'))['max_order'] or 0
        )

        for module, title, description, skill_tags in JAVA_LESSONS:

            lesson, created = Lesson.objects.get_or_create(
                career_track='java_developer',
                title=title,
                defaults={
                    'module': module,
                    'description': description,
                    'skill_tags': skill_tags,
                    'order': last_order + 1,
                }
            )

            if created:
                last_order += 1
                created_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f'Java curriculum ready. '
                f'{created_count} new lessons created. '
                f'{Lesson.objects.count()} total lessons available.'
            )
        )
