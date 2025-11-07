from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.views import View
import json
from .models import Incident

@method_decorator(csrf_exempt, name='dispatch')
class CreateIncidentView(View):
    def post(self, request):
        try:
            data = json.loads(request.body)
            incident = Incident.objects.create(
                description=data['description'],
                status=data['status'],
                source=data['source']
            )
            return JsonResponse({
                'id': incident.id,
                'status': incident.status,
                'created_at': incident.created_at.isoformat()
            }, status=201)
        except KeyError as e:
            return JsonResponse({'error': f'Missing field: {e}'}, status=400)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)

@method_decorator(csrf_exempt, name='dispatch')
class ListIncidentsView(View):
    def get(self, request):
        status = request.GET.get('status')
        if status:
            incidents = Incident.objects.filter(status=status)
        else:
            incidents = Incident.objects.all()

        data = []
        for inc in incidents:
            data.append({
                'id': inc.id,
                'description': inc.description,
                'status': inc.status,
                'source': inc.source,
                'created_at': inc.created_at.isoformat()
            })
        return JsonResponse({'incidents': data}, status=200)


@method_decorator(csrf_exempt, name='dispatch')
class UpdateIncidentStatusView(View):
    def patch(self, request, incident_id):
        try:
            incident = Incident.objects.get(id=incident_id)
            data = json.loads(request.body)
            incident.status = data['status']
            incident.save()
            return JsonResponse({
                'id': incident.id,
                'status': incident.status
            }, status=200)
        except Incident.DoesNotExist:
            return JsonResponse({'error': 'Incident not found'}, status=404)
        except KeyError:
            return JsonResponse({'error': 'Missing status field'}, status=400)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)