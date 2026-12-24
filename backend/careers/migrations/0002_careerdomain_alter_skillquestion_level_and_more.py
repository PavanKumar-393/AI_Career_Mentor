
import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('careers', '0001_initial'),
    ]

    operations = [
        # CareerDomain table already exists from the failed attempt.
        migrations.SeparateDatabaseAndState(
            database_operations=[
                migrations.RunSQL(
                    sql=migrations.RunSQL.noop,
                    reverse_sql=migrations.RunSQL.noop,
                ),
            ],
            state_operations=[
                migrations.CreateModel(
                    name='CareerDomain',
                    fields=[
                        ('id', models.BigAutoField(
                            auto_created=True,
                            primary_key=True,
                            serialize=False,
                            verbose_name='ID'
                        )),
                        ('name', models.CharField(max_length=100, unique=True)),
                        ('slug', models.SlugField(max_length=120, unique=True)),
                        ('description', models.TextField(blank=True)),
                        ('is_active', models.BooleanField(default=True)),
                    ],
                    options={'ordering': ['name']},
                ),
            ],
        ),

        migrations.AlterField(
            model_name='skillquestion',
            name='level',
            field=models.CharField(
                choices=[
                    ('beginner', 'Easy'),
                    ('intermediate', 'Medium'),
                    ('advanced', 'Hard'),
                ],
                max_length=20,
            ),
        ),

        # Add domain_id separately from its foreign-key constraint.
        migrations.SeparateDatabaseAndState(
            database_operations=[
                migrations.RunSQL(
                    sql="""
                        ALTER TABLE careers_assessmentattempt
                        ADD COLUMN domain_id BIGINT NULL
                    """,
                    reverse_sql=migrations.RunSQL.noop,
                ),
            ],
            state_operations=[
                migrations.AddField(
                    model_name='assessmentattempt',
                    name='domain',
                    field=models.ForeignKey(
                        blank=True,
                        null=True,
                        on_delete=django.db.models.deletion.SET_NULL,
                        related_name='assessment_attempts',
                        to='careers.careerdomain',
                    ),
                ),
            ],
        ),

        migrations.RunSQL(
            sql="""
                ALTER TABLE careers_assessmentattempt
                ADD CONSTRAINT careers_attempt_domain_fk
                FOREIGN KEY (domain_id)
                REFERENCES careers_careerdomain(id)
            """,
            reverse_sql=migrations.RunSQL.noop,
        ),

        migrations.CreateModel(
            name='CareerSkill',
            fields=[
                ('id', models.BigAutoField(
                    auto_created=True,
                    primary_key=True,
                    serialize=False,
                    verbose_name='ID'
                )),
                ('name', models.CharField(max_length=100, unique=True)),
                ('is_active', models.BooleanField(default=True)),
                ('domains', models.ManyToManyField(
                    related_name='skills',
                    to='careers.careerdomain',
                )),
            ],
            options={'ordering': ['name']},
        ),

        # Add career_skill_id separately from its foreign-key constraint.
        migrations.SeparateDatabaseAndState(
            database_operations=[
                migrations.RunSQL(
                    sql="""
                        ALTER TABLE careers_skillquestion
                        ADD COLUMN career_skill_id BIGINT NULL
                    """,
                    reverse_sql=migrations.RunSQL.noop,
                ),
            ],
            state_operations=[
                migrations.AddField(
                    model_name='skillquestion',
                    name='career_skill',
                    field=models.ForeignKey(
                        blank=True,
                        null=True,
                        on_delete=django.db.models.deletion.SET_NULL,
                        related_name='questions',
                        to='careers.careerskill',
                    ),
                ),
            ],
        ),

        migrations.RunSQL(
            sql="""
                ALTER TABLE careers_skillquestion
                ADD CONSTRAINT careers_skill_question_fk
                FOREIGN KEY (career_skill_id)
                REFERENCES careers_careerskill(id)
            """,
            reverse_sql=migrations.RunSQL.noop,
        ),
    ]
