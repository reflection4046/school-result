from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from .forms import StudentForm
from io import BytesIO
from pathlib import Path
from django.http import HttpResponse
from django.core.cache import cache
from html import escape
import re
import hashlib
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# Mapping of internal subject keys to Bengali display labels
SUBJECT_LABELS = {
    'bangla': 'বাংলা',
    'english': 'ইংরেজি',
    'math': 'গণিত',
    'environment': 'পরিবেশ',
    'bangla_hand': 'বাংলা হাতের লিখা',
    'english_hand': 'ইংরেজি হাতের লিখা',
    'bangla_oral': 'বাংলা মৌখিক',
    'english_oral': 'ইংরেজি মৌখিক',
    'drawing': 'ড্রাইং',
}

# Ordered subjects for forms/templates
SUBJECT_ORDER = ['bangla', 'english', 'math', 'environment', 'bangla_hand', 'english_hand', 'bangla_oral', 'english_oral', 'drawing']

PDF_FONT_NAME = 'NotoSansBengali'
PDF_FONT_PATH = Path(__file__).resolve().parent.parent / 'static' / 'fonts' / 'NotoSansBengali.ttf'
LATIN_FONT_NAME = 'NotoSans'
LATIN_FONT_PATH = Path(__file__).resolve().parent.parent / 'static' / 'fonts' / 'NotoSans-Regular.ttf'
if PDF_FONT_NAME not in pdfmetrics.getRegisteredFontNames():
    pdfmetrics.registerFont(TTFont(PDF_FONT_NAME, str(PDF_FONT_PATH)))
if LATIN_FONT_NAME not in pdfmetrics.getRegisteredFontNames():
    pdfmetrics.registerFont(TTFont(LATIN_FONT_NAME, str(LATIN_FONT_PATH)))


def pdf_mixed_text(text, style):
    """Use a Latin font for ASCII text and Bengali font for Bengali text."""
    parts = re.split(r'([A-Za-z0-9\s.,()/\-]+)', str(text))
    markup = []
    for part in parts:
        if not part:
            continue
        font_name = LATIN_FONT_NAME if re.fullmatch(r'[A-Za-z0-9\s.,()/\-]+', part) else PDF_FONT_NAME
        markup.append(f'<font name="{font_name}">{escape(part)}</font>')
    return Paragraph(''.join(markup), style)


def index(request):
    students = list(Student.objects.all())
    # attach computed total_avgs to each student for display
    for st in students:
        st.total_avgs = st.total_of_avgs()

    # sort by total average descending and assign a new roll number based on that order
    students.sort(key=lambda x: x.total_avgs, reverse=True)
    for idx, st in enumerate(students, start=1):
        st.new_roll = idx
        st.total_avgs = round(st.total_avgs, 2)

    return render(request, 'results/student_list.html', {'students': students})


def student_create(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = StudentForm()
    subjects = []
    for k in SUBJECT_ORDER:
        label = SUBJECT_LABELS.get(k, k)
        # build bound fields for 4 semesters
        fields = [form[f'{k}_s{i}'] for i in range(1, 5)]
        subjects.append({'key': k, 'label': label, 'fields': fields})
    return render(request, 'results/student_form.html', {
        'form': form,
        'subjects': subjects,
        'is_edit': False,
    })


def student_edit(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('student_detail', pk=student.pk)
    else:
        form = StudentForm(instance=student)

    subjects = []
    for key in SUBJECT_ORDER:
        label = SUBJECT_LABELS.get(key, key)
        fields = [form[f'{key}_s{i}'] for i in range(1, 5)]
        subjects.append({'key': key, 'label': label, 'fields': fields})

    return render(request, 'results/student_form.html', {
        'form': form,
        'subjects': subjects,
        'is_edit': True,
        'student': student,
    })


def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    try:
        student.display_roll = f"{int(student.roll):02d}"
    except (TypeError, ValueError):
        student.display_roll = student.roll
    ranked_students = list(Student.objects.all())
    for ranked_student in ranked_students:
        ranked_student.total_avgs = ranked_student.total_of_avgs()
    ranked_students.sort(key=lambda item: item.total_avgs, reverse=True)
    new_roll = next(
        index
        for index, ranked_student in enumerate(ranked_students, start=1)
        if ranked_student.pk == student.pk
    )

    subjects = student.all_subjects()
    subject_data = []
    for s in subjects:
        ssum = student.sum_subject(s)
        savg = student.avg_subject(s)
        label = SUBJECT_LABELS.get(s, s)
        semesters = [getattr(student, f'{s}_s{i}', None) for i in range(1, 5)]
        subject_data.append({
            'key': s,
            'label': label,
            'semesters': semesters,
            'sum': ssum,
            'avg': round(savg, 2)
        })
    total_avgs = round(student.total_of_avgs(), 2)
    exam_summary = []
    for semester in range(1, 5):
        semester_total = sum(
            getattr(student, f'{subject}_s{semester}')
            for subject in student.all_subjects()
        )
        exam_summary.append({
            'label': f'সেমিস্টার {semester}',
            'total': semester_total,
            'average': round(semester_total / len(student.all_subjects()), 2),
        })

    return render(request, 'results/student_detail.html', {
        'student': student,
        'subject_data': subject_data,
        'total_avgs': total_avgs,
        'exam_summary': exam_summary,
        'new_roll': new_roll,
    })


def semester_subject_report(request, pk):
    student = get_object_or_404(Student, pk=pk)
    subject_rows = []
    semester_totals = []
    semester_averages = []

    for semester in range(1, 5):
        semester_total = sum(
            getattr(student, f'{subject}_s{semester}')
            for subject in student.all_subjects()
        )
        semester_totals.append(semester_total)
        semester_averages.append(round(semester_total / len(student.all_subjects()), 2))

    for subject in student.all_subjects():
        semesters = [
            getattr(student, f'{subject}_s{semester}')
            for semester in range(1, 5)
        ]
        subject_rows.append({
            'label': SUBJECT_LABELS.get(subject, subject),
            'semesters': semesters,
            'sum': sum(semesters),
            'average': round(sum(semesters) / 4.0, 2),
        })

    return render(request, 'results/semester_subject_report.html', {
        'student': student,
        'subject_rows': subject_rows,
        'semester_totals': semester_totals,
        'semester_averages': semester_averages,
        'all_semester_sum': sum(semester_totals),
        'all_semester_average': round(sum(semester_totals) / (4 * len(subject_rows)), 2),
    })


def result_summary_report(request):
    ranked_students = []
    students = list(Student.objects.all())

    def roll_sort_key(student):
        try:
            return (0, int(student.roll), student.roll)
        except (TypeError, ValueError):
            return (1, 0, str(student.roll))

    for student in students:
        student.total_subject_sum = sum(
            student.sum_subject(subject)
            for subject in student.all_subjects()
        )
        student.subject_average = round(
            student.total_subject_sum / (4 * len(student.all_subjects())),
            2,
        )
        try:
            student.display_roll = f"{int(student.roll):02d}"
        except (TypeError, ValueError):
            student.display_roll = student.roll

    students.sort(key=roll_sort_key)

    for student in students:
        subject_rows = []
        for subject in student.all_subjects():
            subject_sum = student.sum_subject(subject)
            subject_rows.append({
                'label': SUBJECT_LABELS.get(subject, subject),
                'sum': subject_sum,
                'average': round(subject_sum / 4.0, 2),
            })
        ranked_students.append({
            'student': student,
            'subject_rows': subject_rows,
            'total_sum': student.total_subject_sum,
            'total_average': student.subject_average,
        })

    if ranked_students:
        base_size = len(ranked_students) // 4
        remainder = len(ranked_students) % 4
        page_sizes = [
            base_size + (1 if page_index < remainder else 0)
            for page_index in range(4)
        ]
        starts = []
        position = 0
        for page_size in page_sizes:
            starts.append((position, position + page_size))
            position += page_size
        print_pages = [
            ranked_students[start:end]
            for start, end in starts
        ]
    else:
        print_pages = []
    while len(print_pages) < 4:
        print_pages.append([])

    print_pages = print_pages[:4]

    return render(request, 'results/result_summary_report.html', {
        'ranked_students': ranked_students,
        'print_pages': print_pages,
    })


def all_students_pdf(request):
    """Generate a printable PDF with all students, ranked by total average."""
    semester_fields = [
        f'{subject}_s{semester}'
        for subject in SUBJECT_ORDER
        for semester in range(1, 5)
    ]
    fingerprint_rows = list(
        Student.objects.values_list('pk', 'name', 'roll', *semester_fields)
    )
    fingerprint = hashlib.sha1(repr(fingerprint_rows).encode('utf-8')).hexdigest()
    cache_key = f'students-pdf-v2-{fingerprint}'
    cached_pdf = cache.get(cache_key)
    if cached_pdf is not None:
        response = HttpResponse(cached_pdf, content_type='application/pdf')
        response['Content-Disposition'] = 'attachment; filename="students.pdf"'
        return response

    students = list(Student.objects.all())
    # compute totals and sort
    for st in students:
        st.total_avgs = st.total_of_avgs()
    students.sort(key=lambda x: x.total_avgs, reverse=True)
    for idx, st in enumerate(students, start=1):
        st.new_roll = idx
        st.total_avgs = round(st.total_avgs, 2)

    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, leftMargin=30, rightMargin=30, topMargin=30, bottomMargin=18)
    elements = []
    styles = getSampleStyleSheet()
    title_style = styles['Title']
    title_style.fontName = PDF_FONT_NAME
    title_style.fontSize = 18
    title_style.shaping = True
    title = Paragraph('শিক্ষার্থী তালিকা', title_style)
    elements.append(title)
    elements.append(Spacer(1, 12))

    header_style = styles['Normal']
    header_style.fontName = PDF_FONT_NAME
    header_style.fontSize = 10
    header_style.shaping = True

    body_style = styles['Normal'].clone('PDFBody')
    body_style.fontName = PDF_FONT_NAME
    body_style.fontSize = 9
    body_style.shaping = True

    data = [[pdf_mixed_text(text, header_style) for text in [
        'নাম', 'রোল', 'নতুন রোল', 'গড় (সকল বিষয়)'
    ]]]
    for s in students:
        data.append([
            pdf_mixed_text(s.name, body_style),
            pdf_mixed_text(s.roll, body_style),
            pdf_mixed_text(s.new_roll, body_style),
            pdf_mixed_text(f"{s.total_avgs:.2f}", body_style),
        ])

    table = Table(data, colWidths=[220, 60, 60, 80], repeatRows=1)
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.lightgrey),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('ALIGN', (1, 1), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, -1), PDF_FONT_NAME),
    ]))

    elements.append(table)
    doc.build(elements)

    pdf = buffer.getvalue()
    buffer.close()
    cache.set(cache_key, pdf, timeout=300)
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="students.pdf"'
    response.write(pdf)
    return response
