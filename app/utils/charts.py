import matplotlib
matplotlib.use('agg')   # <- Add this line at the very top

import io
import matplotlib.pyplot as plt
from fastapi.responses import StreamingResponse
import pandas as pd
import io
import matplotlib.pyplot as plt
from fastapi.responses import StreamingResponse
import pandas as pd

def plot_top_medications(df):
    plt.figure(figsize=(10,6))
    plt.bar(df['Medication'], df['count'], color='skyblue')
    plt.xticks(rotation=45, ha='right')
    plt.title("Top 10 Medications")
    plt.ylabel("Number of Patients")
    plt.tight_layout()
    
    buf = io.BytesIO()
    plt.savefig(buf, format='png')
    buf.seek(0)
    plt.close()
    return buf

def plot_billing_stats(df):
    plt.figure(figsize=(10,6))
    plt.barh(df['Medical Condition'], df['avg_billing'], color='orange')
    plt.xlabel("Average Billing Amount")
    plt.ylabel("Medical Condition")
    plt.title("Top Conditions by Average Billing")
    plt.tight_layout()
    
    buf = io.BytesIO()
    plt.savefig(buf, format='png')
    buf.seek(0)
    plt.close()
    return buf