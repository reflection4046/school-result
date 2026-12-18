from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('results', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='student',
            name='drawing_s1',
            field=models.IntegerField(default=0),
        ),
        migrations.AddField(
            model_name='student',
            name='drawing_s2',
            field=models.IntegerField(default=0),
        ),
        migrations.AddField(
            model_name='student',
            name='drawing_s3',
            field=models.IntegerField(default=0),
        ),
        migrations.AddField(
            model_name='student',
            name='drawing_s4',
            field=models.IntegerField(default=0),
        ),
        migrations.RemoveField(
            model_name='student',
            name='drawing',
        ),
    ]
