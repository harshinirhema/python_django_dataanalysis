import os
import io
import base64
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

from django.shortcuts import render, redirect
from django.conf import settings
from django.core.files.storage import FileSystemStorage


# 1. HOME PAGE AND UPLOAD
def home(request):
    if request.method == 'POST':
        file = request.FILES.get('csv_file')
        if file:
            fs = FileSystemStorage(location=settings.MEDIA_ROOT)
            filename = fs.save(file.name, file)
            request.session['csv_file'] = filename
            request.session.modified = True
            return redirect('home')

    filename = request.session.get('csv_file')
    return render(request, 'home.html', {
        'filename': filename
    })


# 2. READ CSV FILE
def read_csv(request):
    filename = request.session.get('csv_file')
    if not filename:
        return None
    path = os.path.join(settings.MEDIA_ROOT, filename)
    if not os.path.exists(path):
        return None
    df = pd.read_csv(path)
    return df


# 3. PANDAS PAGE
def pandas_page(request):
    df = read_csv(request)
    if df is None:
        return redirect('home')

    result = None
    operation = request.GET.get('operation')

    if operation == 'display':
        result = df.to_html(classes='data-table', index=False)
    elif operation == 'head':
        result = df.head().to_html(classes='data-table', index=False)
    elif operation == 'tail':
        result = df.tail().to_html(classes='data-table', index=False)
    elif operation == 'shape':
        result = f"<p>Shape: {df.shape}</p>"
    elif operation == 'columns':
        result = f"<p>Columns: {list(df.columns)}</p>"
    elif operation == 'describe':
        result = df.describe().to_html(classes='data-table')

    return render(request, 'pandas.html', {
        'result': result,
        'operation': operation
    })


# 4. NUMPY PAGE
def numpy_page(request):
    df = read_csv(request)
    if df is None:
        return redirect('home')

    columns = list(df.columns)
    result = None
    selected_col = request.GET.get('column')
    operation = request.GET.get('operation')

    if selected_col and operation:
        numeric_series = pd.to_numeric(df[selected_col], errors='coerce').dropna()
        arr = numeric_series.to_numpy()
        if arr.size > 0:
            if operation == 'array':
                result = arr.tolist()
            elif operation == 'sum':
                result = float(np.sum(arr))
            elif operation == 'mean':
                result = float(np.mean(arr))
            elif operation == 'max':
                result = float(np.max(arr))
            elif operation == 'min':
                result = float(np.min(arr))

    return render(request, 'numpy.html', {
        'columns': columns,
        'selected_col': selected_col,
        'operation': operation,
        'result': result
    })


# 5. MATPLOTLIB PAGE
def matplotlib_page(request):
    df = read_csv(request)
    if df is None:
        return redirect('home')

    x_columns = list(df.columns)
    y_columns = list(df.select_dtypes(include='number').columns)
    chart_image = None

    if request.method == 'POST':
        x_col = request.POST.get('x_column')
        y_col = request.POST.get('y_column')

        if x_col and y_col:
            fig, ax = plt.subplots(figsize=(8, 4))
            ax.plot(df[x_col], df[y_col], marker='o')
            ax.set_xlabel(x_col)
            ax.set_ylabel(y_col)
            ax.set_title(f"{y_col} vs {x_col}")
            plt.xticks(rotation=45)
            plt.tight_layout()

            buffer = io.BytesIO()
            fig.savefig(buffer, format='png')
            buffer.seek(0)
            chart_image = base64.b64encode(buffer.getvalue()).decode('utf-8')
            buffer.close()
            plt.close(fig)

    return render(request, 'matplotlib.html', {
        'x_columns': x_columns,
        'y_columns': y_columns,
        'chart_image': chart_image
    })