from django.shortcuts import render, redirect
from iConnect.models import IConference, Organizer, Room, Booking, Participant, Speaker, Speaker_Conference
from django.urls import reverse
from django.http import HttpResponse, HttpResponseRedirect
from django.db.models import Q
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from datetime import datetime

# Create your views here.
def index(request):
    return render(request, 'index.html') 

def home(request):
    return render(request, 'home.html')

def home2(request):
    search_query = request.GET.get('search_query', '')

    display_speakericon = Speaker_Conference.objects.select_related('speaker', 'iConference').all()

    if search_query:
        display_speakericon = display_speakericon.filter(
            Q(speaker__speaker_name__icontains=search_query) |
            Q(iConference__iConference_name__icontains=search_query)
        ).distinct() 

    grouped_data = {}
    organizer_name = "Organizer"

    if request.user.is_authenticated:
        try:
            organizer = Organizer.objects.get(organizer_email=request.user.email)
            organizer_name = organizer.organizer_name
        except Organizer.DoesNotExist:
            organizer_name = "Organizer"

    for sc in display_speakericon:
        iConference_name = sc.iConference.iConference_name
        speaker_name = sc.speaker.speaker_name

        if iConference_name not in grouped_data:
            grouped_data[iConference_name] = []

        grouped_data[iConference_name].append(speaker_name)

    context = {
        'grouped_data': grouped_data,
        'organizer_name': organizer_name,
        'search_query': search_query 
    }

    return render(request, 'home2.html', context)

def neworganizer(request):
    search_query = request.GET.get('search_query', '')

    if search_query:
        displaydata = Organizer.objects.filter(organizer_name__icontains=search_query).values()
    else:
        displaydata = Organizer.objects.all().values()

    if request.method=='POST':
        organizer_id=request.POST['organizer_id']
        organizer_name=request.POST['organizer_name']
        organizer_email=request.POST['organizer_email']
        organizer_nophone=request.POST['organizer_nophone']
        organizer_address=request.POST['organizer_address']
        username = request.POST['username']
        password1 = request.POST['password1']
        password2 = request.POST['password2']

        if password1 != password2:
            return render(request, 'organizer.html', {'displaydata': displaydata, 'search_query': search_query,  'error': 'Passwords do not match'})

        try:
            user = User.objects.create_user(username=username, email=organizer_email, password=password1)
            
            Organizer.objects.create(
                organizer_id=organizer_id,
                organizer_name=organizer_name,
                organizer_email=organizer_email,
                organizer_nophone=organizer_nophone,
                organizer_address=organizer_address
            )
            login(request, user)
            return redirect('login_organizer') 
        except Exception as e:
            return render(request, 'organizer.html', {'displaydata': displaydata, 'search_query': search_query, 'error': str(e)})

    return render(request, 'organizer.html', {'displaydata': displaydata, 'search_query': search_query})

def update_organizer(request, organizer_id):
    updateid = Organizer.objects.get(organizer_id=organizer_id)
    dict={
        'updateid' : updateid
    }
    return render(request, "update_organizer.html", dict)

def updatedata_organizer(request, organizer_id):
    data = Organizer.objects.get(organizer_id=organizer_id)
    data.organizer_name = request.POST['organizer_name']
    data.organizer_email = request.POST['organizer_email']
    data.organizer_nophone = request.POST['organizer_nophone']
    data.organizer_address = request.POST['organizer_address']
    data.save()

    return HttpResponseRedirect(reverse("organizer"))

def viewdelete_organizer(request, organizer_id):
    deletedata = Organizer.objects.get(organizer_id=organizer_id)
    dict={
        'deletedata' : deletedata
    }
    return render(request, "delete_organizer.html", dict)

def deletedata_organizer(request, organizer_id):
    deletedata = Organizer.objects.get(organizer_id=organizer_id)
    deletedata.delete()

    return HttpResponseRedirect(reverse("organizer"))

def newroom(request):
    search_query = request.GET.get('search_query', '')

    if search_query:
        displaydata = Room.objects.filter(room_name__icontains=search_query).values()
    else:
        displaydata = Room.objects.all().values()

    if request.method=='POST':
        room_id=request.POST['room_id']
        room_name=request.POST['room_name']
        building=request.POST['building']
        capacity=request.POST['capacity']
        data=Room(room_id=room_id, room_name=room_name, building=building, capacity=capacity)
        data.save()

        context={
            'displaydata': displaydata,
            'search_query': search_query
        }

        return render(request, "room.html", context)
    else:
        dict={
            'displaydata': displaydata,
        }
    return render(request, "room.html", dict)

def update_room(request, room_id):
    updateid = Room.objects.get(room_id=room_id)
    dict={
        'updateid' : updateid
    }
    return render(request, "update_room.html", dict)

def updatedata_room(request, room_id):
    data = Room.objects.get(room_id=room_id)
    data.room_name = request.POST['room_name']
    data.building = request.POST['building']
    data.capacity = request.POST['capacity']
    data.save()

    return HttpResponseRedirect(reverse("room"))

def viewdelete_room(request, room_id):
    deletedata = Room.objects.get(room_id=room_id)
    dict={
        'deletedata' : deletedata
    }
    return render(request, "delete_room.html", dict)

def deletedata_room(request, room_id):
    deletedata = Room.objects.get(room_id=room_id)
    deletedata.delete()

    return HttpResponseRedirect(reverse("room"))

def signup_participant(request):
    if request.method == 'POST':
        participant_id = request.POST['participant_id']
        participant_name = request.POST['participant_name']
        participant_email = request.POST['participant_email']
        participant_nophone = request.POST['participant_nophone']
        username = request.POST['username']
        password1 = request.POST['password1']
        password2 = request.POST['password2']

        if password1 != password2:
            return render(request, 'signup_participant.html', {'error': 'Passwords do not match'})

        try:
            user = User.objects.create_user(username=username, email=participant_email, password=password1)
            
            Participant.objects.create(
                participant_id=participant_id,
                participant_name=participant_name,
                participant_email=participant_email,
                participant_nophone=participant_nophone
            )
            login(request, user)  
            return redirect('login_participant')  
        except Exception as e:
            return render(request, 'signup_participant.html', {'error': str(e)})
    
    return render(request, 'signup_participant.html')

def login_participant(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')  
        else:
            return render(request, 'login_participant.html', {'error': 'Invalid username or password'})
    
    return render(request, 'login_participant.html')

def login_organizer(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home2')  
        else:
            return render(request, 'login_organizer.html', {'error': 'Invalid username or password'})
    
    return render(request, 'login_organizer.html')

def speaker(request):
    speaker = Speaker.objects.all().values()
    icon = IConference.objects.all().values()

    if request.method == 'POST':
        speaker_id = request.POST['speaker_id']
        speaker_name = request.POST['speaker_name']
        speaker_email = request.POST['speaker_email']
        speaker_address = request.POST['speaker_address']
        speaker_nophone = request.POST['speaker_nophone']
        iConference_id = request.POST['selecticonid']

        dataspeaker = Speaker(speaker_id=speaker_id, speaker_name=speaker_name, speaker_email=speaker_email, speaker_address=speaker_address, speaker_nophone=speaker_nophone)
        dataspeaker.save()

        dataspeakericon = Speaker_Conference(speaker=dataspeaker, iConference_id=iConference_id)
        dataspeakericon.save()

        return redirect('display_icon')
    else:
        dict={
            'speaker': speaker,
            'icon': icon
        }
    return render(request, "speaker.html", dict)

def iConference(request):
    search_query = request.GET.get('search_query', '')

    if search_query:
        icon = IConference.objects.select_related('organizer', 'room').filter(
            Q(iConference_name__icontains=search_query)
        )
    else:
        icon = IConference.objects.select_related('organizer', 'room').all()

    organizer = Organizer.objects.all().values()
    room = Room.objects.all().values()

    if request.method == 'POST':
        iConference_id = request.POST['iConference_id']
        iConference_name = request.POST['iConference_name']
        date = request.POST['date']
        time = request.POST['time']
        organizer_id = request.POST['selectorganizerid']
        room_id = request.POST['selectroomid']

        organizernew = Organizer.objects.get(organizer_id=organizer_id)
        roomnew = Room.objects.get(room_id=room_id)
        data = IConference(iConference_id=iConference_id, iConference_name=iConference_name, date=date, time=time, organizer=organizernew, room=roomnew)
        data.save()

        context={
            'icon': icon,
            'organizer': organizer,
            'room': room
        }

        return render(request, "iconference.html", context)
    else:
        dict={
            'icon': icon,
            'organizer': organizer,
            'room': room
        }
    return render(request, "iconference.html", dict)

def update_icon(request, iConference_id):
    updateid = IConference.objects.get(iConference_id=iConference_id)
    formatted_date = updateid.date.strftime('%Y-%m-%d') 
    formatted_time = updateid.time.strftime('%H:%M') 
    organizer = Organizer.objects.all().values()
    room = Room.objects.all().values()
    dict={
        'updateid' : updateid,
        'formatted_date': formatted_date,  
        'formatted_time': formatted_time,
        'organizer': organizer,
        'room': room
    }
    return render(request, "update_icon.html", dict)

def updatedata_icon(request, iConference_id):
    data = IConference.objects.get(iConference_id=iConference_id)
    data.iConference_name = request.POST['iConference_name']
    data.date = request.POST['date']
    data.time = request.POST['time']
    organizer_id = request.POST['selectorganizerid']
    room_id = request.POST['selectroomid']

    data.organizer = Organizer.objects.get(organizer_id=organizer_id)
    data.room = Room.objects.get(room_id=room_id)
    data.save()

    return HttpResponseRedirect(reverse("iConference"))

def viewdelete_icon(request, iConference_id):
    deletedata = IConference.objects.get(iConference_id=iConference_id)
    dict={
        'deletedata' : deletedata
    }
    return render(request, "delete_icon.html", dict)

def deletedata_icon(request, iConference_id):
    deletedata = IConference.objects.get(iConference_id=iConference_id)
    deletedata.delete()

    return HttpResponseRedirect(reverse("iConference"))

def display_icon(request):
    search_query = request.GET.get('search_query', '')

    if search_query:
        display_icon = IConference.objects.select_related('organizer', 'room').prefetch_related('speaker_conference_set__speaker') \
            .filter(
                Q(iConference_name__icontains=search_query) |
                Q(organizer__organizer_name__icontains=search_query) |
                Q(speaker_conference__speaker__speaker_name__icontains=search_query) |
                Q(room__room_name__icontains=search_query)
            ).distinct()
    else:
        display_icon = IConference.objects.select_related('organizer', 'room').prefetch_related('speaker_conference_set__speaker').all()
    
    conference_data = []

    for icon in display_icon:
        conference_info = {
            'iConference_name': icon.iConference_name,  
            'date': icon.date,
            'time': icon.time,
            'organizer': icon.organizer,
            'room': icon.room,
            'speakers': []  
        }

        for sc in icon.speaker_conference_set.all():  
            speaker_name = sc.speaker.speaker_name  
            conference_info['speakers'].append(speaker_name)  

        conference_data.append(conference_info)  

    context = {
        'displaydata': conference_data,
        'search_query': search_query  
    }
    
    return render(request, "display_icon.html", context)

def booking(request):
    booking = Booking.objects.all().values()
    icon = IConference.objects.all().values()

    if not request.user.is_authenticated:
        return redirect('login')

    try:
        participant = Participant.objects.get(participant_email=request.user.email)
    except Participant.DoesNotExist:
        return render(request, 'error.html', {'error': 'Participant not found'})

    if request.method == 'POST':
        date = request.POST['date']
        icon_id = request.POST['selecticonid']

        iconference = IConference.objects.get(iConference_id=icon_id)

        data = Booking(booking_date=date, participant=participant, iconference=iconference)
        data.save()

        return redirect('display_icon')
    else:
        dict={
            'icon': icon,
            'booking': booking
        }
    return render(request, "booking.html", dict)

def display_room(request):
    search_query = request.GET.get('search_query', '')

    if search_query:
        displaydata = Room.objects.filter(room_name__icontains=search_query).values()
    else:
        displaydata = Room.objects.all().values()

    context={
        'displaydata':displaydata,
        'search_query': search_query
    }
    return render(request,"display_room.html", context)

def display_organizer(request):
    search_query = request.GET.get('search_query', '')

    if search_query:
        displaydata = Organizer.objects.filter(organizer_name__icontains=search_query).values()
    else:
        displaydata = Organizer.objects.all().values()

    context={
        'displaydata':displaydata,
        'search_query': search_query
    }
    return render(request,"display_organizer.html", context)

def display_speaker(request):
    search_query = request.GET.get('search_query', '')

    if search_query:
        displaydata = Speaker.objects.filter(speaker_name__icontains=search_query).values()
    else:
        displaydata = Speaker.objects.all().values()

    context={
        'displaydata':displaydata,
        'search_query': search_query
    }

    return render(request, "display_speaker.html", context)

def display_user(request):
    search_query = request.GET.get('search_query', '')

    if search_query:
        displaydata = Participant.objects.filter(participant_name__icontains=search_query).values()
    else:
        displaydata = Participant.objects.all().values()

    context={
        'displaydata':displaydata,
        'search_query': search_query
    }

    return render(request, "display_user.html", context)

def display_booking(request):
    search_query = request.GET.get('search_query', '')

    if search_query:
        displaydata = Booking.objects.select_related('participant', 'iconference').filter(
            Q(iconference__iConference_name__icontains=search_query) |
            Q(participant__participant_name__icontains=search_query)
        ).distinct()
    else:
        displaydata = Booking.objects.select_related('participant', 'iconference').all()

    context={
        'displaydata':displaydata,
        'search_query': search_query
    }

    return render(request, "display_booking.html", context)



