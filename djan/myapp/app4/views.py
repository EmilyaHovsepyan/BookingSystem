from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse, JsonResponse
from django.db.models import F
from django.db import connection
from datetime import date, time, datetime
import json

from myapp.app2.models import TennisClub, SlotAvailability

def CourtDetails(request, idd):

    res = TennisClub.objects.get(pk = idd)

    # print(connection.queries[-1]['sql'])

    data = {
        'name' : res.name,
        'location' : res.location,
        'quantity' : res.quantity,
        'price' : res.price,
        'image_main' : res.image_main.url if res.image_main else '/media/tennis_clubs/9.jpg/',
        'image_hover1' : res.image_hover1.url if res.image_hover1 else '/media/tennis_clubs/1.jpg/',
        'image_hover2' : res.image_hover2.url if res.image_hover1 else '/media/tennis_clubs/2.png/',
        'image_hover3': res.image_hover3.url if res.image_hover3 else '/media/tennis_clubs/2.png/',
        'surface' : res.surface,
        'phone_number': res.phone_number, 
        'id' : idd,
        'username' : request.user.username if request.user else ''
    }
    print(request.user)
    print(request.user.username)
    print('hiiiiiii')

    return render(request, 'app4/CourtDetails.html', {'data':json.dumps(data)})


def AjaxCourt(request):
    
    idd = json.loads(request.body)['id']
    print(f"the id is {idd}")

    d = json.loads(request.body)['date']
    day, month = d.split(' ')
    year = datetime.now().year
    date_obj = f"{day} {month} {year}"
    date_obj = datetime.strptime(date_obj, "%d %B %Y")

    res = get_object_or_404(TennisClub, pk = idd)

    if res:
        k = SlotAvailability.objects.filter(TennisClub = res, date = date_obj)

    print(k)
    slot = {}
    for i in k:
        slot[i.time.strftime('%H:%M')] = i.taken

    print(slot)

    return JsonResponse({'success':True, 'mapp':slot})


def AjaxBookCourt(request):
    print('ajaxcheached')

    res = json.loads(request.body)
    idd = res['id']
    print(res)

    day, month = res['bookday'].split(' ')
    year = datetime.now().year
    date_obj = f"{year} {day} {month}"
    date_obj = datetime.strptime(date_obj, "%Y %d %B").date()
    print(date_obj)
   
    res = res['timetable']
    court = get_object_or_404(TennisClub, pk = idd)

    for i in res:
        time = datetime.strptime(i, "%H:%M").time()
        print(time)

        try:
            obj = SlotAvailability.objects.get(TennisClub = court, date = date_obj, time = time)
            SlotAvailability.objects.filter(pk = obj.pk).update(taken = F"taken" + 1)
        except:
            SlotAvailability.objects.create(TennisClub = court, date = date_obj, time = time)

    return JsonResponse({'success':True})