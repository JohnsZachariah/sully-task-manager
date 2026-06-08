import pytest

import os

import csv

from project import Task, add_task, delete_task, complete_task, change_priority

@pytest.fixture(autouse=True)
def csv_file():
    filename="tasks.csv"
    with open(filename,mode="w",newline="",encoding="utf-8") as file:
        writer=csv.DictWriter(file,fieldnames=["Task","Priority","Completed"])
        writer.writeheader()
        writer.writerows([
            {"Task":"Buy Groceries","Priority":"Medium","Completed":"False"},
            {"Task":"Study","Priority":"High","Completed":"False"},
            {"Task":"Pray","Priority":"High","Completed":"True"},
            {"Task":"Play","Priority":"Low","Completed":"False"}
        ])

    yield filename

    os.remove(filename)

def test_delete_existing_task(csv_file):
    delete_task(csv_file,"Buy Groceries")
    with open(csv_file,mode="r") as f:
        reader=list(csv.DictReader(f))
        assert not any(row["Task"]=="Buy Groceries" for row in reader)

def test_delete_non_existing_task(csv_file):
    delete_task(csv_file,"Cook")
    with open(csv_file,mode="r") as f:
        reader=list(csv.DictReader(f))
        assert len(reader)==4

def test_complete_task(csv_file):
    complete_task(csv_file,"Buy Groceries")
    with open(csv_file,mode="r") as f:
        reader=list(csv.DictReader(f))
        for row in reader:
            if row["Task"]=="Buy Groceries":
                assert row["Completed"]=="True"


def test_add_task(csv_file):
    new_task=Task("Nap","High","False")
    add_task(csv_file,new_task)
    with open(csv_file,mode="r") as f:
        reader=list(csv.DictReader(f))
        assert any(new_task.task==row["Task"] for row in reader)

def test_change_priority(csv_file):
    change_priority(csv_file,"Play","High")
    with open(csv_file,mode="r") as f:
        reader=list(csv.DictReader(f))
        for row in reader:
            if row["Task"]=="Play":
                assert row["Priority"]=="High"

