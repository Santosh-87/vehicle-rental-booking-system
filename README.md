# Vehicle Rental Booking & Daily Movement Chart System

A lightweight Django web application for managing vehicle bookings, daily movement charts, and priority-based processing. Built using Python and Django, with a custom in-memory data structure backend using Linked Lists, Queues, Stacks, and Priority Queues.

# Table of Contents

- Project Overview

- Features

- Data Structures Used

- Installation

- Usage

- Contributing


# Project Overview

This project helps vehicle rental businesses track daily bookings efficiently. Users can:

- Add, edit, and process bookings.

- Track booking history.

- Prioritize bookings using a priority queue.

- Undo actions with a stack-based undo system.

- Maintain an in-memory data structure without relying on a database (can be extended to use PostgreSQL or other DBs).

# Features

- Daily Movement Chart – View bookings for a given date, sorted by serial number.

- Add Booking – Capture details like description, pax, time, hotel, agent, vehicle, bill, net payment, and priority.

- Process Booking – Mark bookings as processed via FIFO queue or by priority.

- Undo Last Action – Revert the last added or processed booking.

- All Bookings View – Recursively view all bookings across dates.

- Manual Priority Management – Update the priority of bookings dynamically.

# Data Structures Used

- Linked List	Store bookings and history sequentially.
- Stack	Undo last operations efficiently (LIFO).
- Queue	Process bookings in FIFO order.
- Priority Queue	Process bookings based on priority (custom linked-list implementation).


# Installation

- Clone the repository

    git clone https://github.com/Santosh-Lama/vehicle-rental-booking.git
    cd vehicle-rental-booking


- Create a virtual environment

    python -m venv venv


- Activate the virtual environment

    Windows:

    venv\Scripts\activate


    macOS / Linux:

    source venv/bin/activate


- Install dependencies

    pip install django


- Run the development server

    python manage.py runserver


- Open your browser at http://127.0.0.1:8000/

# Usage

- Daily Movement Chart: Default page shows today’s bookings.

- Add Booking: Click “➕ Add New Booking” and fill the form.

- Process Next Booking: Use the “▶️ Process Next Booking (Queue)” button for FIFO processing.

- Process Highest Priority Booking: Use the “⭐ Process Highest Priority Booking” button to process the highest priority unprocessed booking.

- Undo Last Booking: Use “🔙 Undo Last Booking (Stack)” to revert the last action.

- Update Priority: Directly edit the priority field in the table and click “Save”.


# Contributing

Contributions are welcome!

Fork the repository.

Create a feature branch: git checkout -b feature/my-feature

Commit your changes: git commit -m "Add my feature"

Push to the branch: git push origin feature/my-feature

Open a Pull Request.