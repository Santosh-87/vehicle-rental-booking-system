from django import forms
from datetime import date

class BookingForm(forms.Form):
    # Movement Chart fields (matching your sheet)
    sn = forms.IntegerField(label="S.N.", required=False, min_value=1)
    date = forms.DateField(label="Date", widget=forms.DateInput(attrs={"type": "date"}), initial=date.today)
    description = forms.CharField(label="Description", max_length=200)
    pax = forms.IntegerField(label="Pax", min_value=0)
    time = forms.CharField(label="Time", max_length=20, help_text="e.g., 09:00")
    hotel = forms.CharField(label="Hotel", max_length=100)
    agent = forms.CharField(label="Agent", max_length=100)
    vehicle_details = forms.CharField(label="Vehicle Details", max_length=100)
    remarks = forms.CharField(label="Remarks", max_length=200, required=False)
    bill_amount = forms.FloatField(label="Bill Amount", min_value=0)
    net_payment = forms.FloatField(label="Net Payment", min_value=0)

    # Priority field (visible for testing PriorityQueue)
    priority = forms.IntegerField(
        label="Priority (lower = urgent)",
        required=False,
        initial=5,
        help_text="Lower numbers are processed first"
    )
