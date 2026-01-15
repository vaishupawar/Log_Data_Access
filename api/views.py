from django.shortcuts import render

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from datetime import datetime
from .utils import LOGS


@api_view(["GET"])
def get_logs(request):
    """
    Returns all logs with optional filters
    """
    logs = LOGS
    # Reads level,component,start_time,end_time filters from URL
    level = request.GET.get("level")
    component = request.GET.get("component")
    start_time = request.GET.get("start_time")
    end_time = request.GET.get("end_time")

    if level:  #Filter by level
        logs = [l for l in logs if l["level"] == level]

    if component:  #Filter by component
        logs = [l for l in logs if l["component"] == component]

    if start_time:  #Filter by start_time
        start_time = datetime.strptime(start_time, "%Y-%m-%d %H:%M:%S")
        logs = [l for l in logs if l["timestamp"] >= start_time]

    if end_time:  #Filter by end_time
        end_time = datetime.strptime(end_time, "%Y-%m-%d %H:%M:%S")
        logs = [l for l in logs if l["timestamp"] <= end_time]

    # Convert datetime to string for JSON
    response = []
    for log in logs:
        response.append({
            **log,
            "timestamp": log["timestamp"].strftime("%Y-%m-%d %H:%M:%S")  #Converts datetime to string
        })

    return Response(response)


@api_view(["GET"])
def get_log_by_id(request, log_id): 
    """
    Returns a single log by ID
    """
    for log in LOGS:  #Find matching log
        if log["id"] == log_id:  #Check if ID matches
            log["timestamp"] = log["timestamp"].strftime("%Y-%m-%d %H:%M:%S")  #Convert timestamp to string
            return Response(log)

    return Response(
        {"error": f"Log with id {log_id} not found"}, # If id didn't match
        status=status.HTTP_404_NOT_FOUND
    )


@api_view(["GET"])
def get_log_stats(request):
    """
    Returns statistics of logs
    """
    total = len(LOGS) #Total number of logs
    by_level = {}       #Store level
    by_component = {}      # Store Component

    for log in LOGS:
        by_level[log["level"]] = by_level.get(log["level"], 0) + 1 #Increments count for each log level
        by_component[log["component"]] = by_component.get(log["component"], 0) + 1 #Increments count for each component

    return Response({
        "total_logs": total,
        "logs_by_level": by_level,
        "logs_by_component": by_component
    })
