from datetime import date as sysdate 
from django.shortcuts import render, redirect
from .forms import BookingForm
from .data_structures import memory_store

COLUMN_MAPPING = {
    "sn": "S.N.",
    "description": "Description",
    "pax": "Pax",
    "time": "Time",
    "hotel": "Hotel",
    "agent": "Agent",
    "vehicle_details": "Vehicle Details",
    "bill_amount": "Bill Amount",
    "net_payment": "Net Payment",
    "remarks": "Remarks",
}

def _date_str(d):
    return str(d)

def movement_chart(request, chart_date=None):
    if chart_date is None:
        chart_date = _date_str(sysdate.today())

    day = memory_store.get_day(chart_date)
    rows = sorted(day.traverse_bookings(), key=lambda b: int(b["sn"]))

    context = {
        "chart_date": chart_date,
        "rows": rows,
        "columns": COLUMN_MAPPING,
    }
    return render(request, "movement_chart.html", context)

def add_booking(request, chart_date=None):
    if chart_date is None:
        chart_date = _date_str(sysdate.today())

    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            chart_date = str(data["date"])

            sn_val = data.get("sn")
            sn = int(sn_val) if sn_val not in (None, "") else 0

            pax_val = data.get("pax")
            pax = int(pax_val) if pax_val not in (None, "") else 0

            bill_val = data.get("bill_amount")
            bill_amount = float(bill_val) if bill_val not in (None, "") else 0.0

            net_val = data.get("net_payment")
            net_payment = float(net_val) if net_val not in (None, "") else 0.0

            priority_val = data.get("priority")
            try:
                priority = int(priority_val) if priority_val not in (None, "") else 5
            except ValueError:
                priority = 5

            booking = {
                "sn": sn,
                "date": chart_date,
                "description": data.get("description", ""),
                "pax": pax,
                "time": data.get("time", ""),
                "hotel": data.get("hotel", ""),
                "agent": data.get("agent", ""),
                "vehicle_details": data.get("vehicle_details", ""),
                "remarks": data.get("remarks", ""),
                "bill_amount": bill_amount,
                "net_payment": net_payment,
                "processed": False,
                "priority": priority
            }

            day = memory_store.get_day(chart_date)
            day.add_booking(booking)
            return redirect("movement_chart", chart_date=chart_date)
    else:
        form = BookingForm()

    return render(request, "add_booking.html", {"form": form, "chart_date": chart_date})

def process_next(request, chart_date):
    day = memory_store.get_day(chart_date)
    day.process_next()
    return redirect("movement_chart", chart_date=chart_date)

def process_next_priority(request, chart_date):
    day = memory_store.get_day(chart_date)
    day.process_next_priority()
    return redirect("movement_chart", chart_date=chart_date)

def undo_last(request, chart_date):
    day = memory_store.get_day(chart_date)
    day.undo_last()
    return redirect("movement_chart", chart_date=chart_date)

def goto_date(request):
    if request.method == "POST":
        d = request.POST.get("chart_date")
        if d:
            return redirect("movement_chart", chart_date=d)
    return redirect("movement_chart_today")

def update_priority(request, chart_date):
    """Update the priority of a booking given `sn` and `new_priority` from POST data."""
    day = memory_store.get_day(chart_date)

    if request.method == "POST":
        sn = request.POST.get("sn")
        new_priority = request.POST.get("priority")

        if sn and new_priority:
            # find booking and update priority
            current = day.bookings_ll.head
            found = False
            while current:
                if str(current.data.get("sn")) == str(sn):
                    current.data["priority"] = int(new_priority)
                    found = True
                    break
                current = current.next

            if found:
                # rebuild priority queue
                tmp = []
                while not day.priority_queue.is_empty():
                    tmp.append(day.priority_queue.dequeue())
                for b in tmp:
                    day.priority_queue.enqueue(b, b.get("priority", 1))

    return redirect("movement_chart", chart_date=chart_date)



def all_bookings(request):
    columns = {
        "sn": "S.N.",
        "date": "Date",
        "description": "Description",
        "pax": "Pax",
        "time": "Time",
        "hotel": "Hotel",
        "agent": "Agent",
        "vehicle_details": "Vehicle Details",
        "remarks": "Remarks",
        "bill_amount": "Bill Amount",
        "net_payment": "Net Payment",
    }

    rows = memory_store.recursive_all_bookings()

    return render(request, "all_bookings.html", {
        "columns": columns,
        "rows": rows,
        "chart_date": _date_str(sysdate.today())
    })
