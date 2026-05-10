from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Video
from .serializers import VideoSerializer
from django.http import Http404

# 视图层定义

class ListVideo(APIView):
	"""
	获取视频列表或创建新视频资源。
	"""
	def get(self, request):
		videos = Video.objects.all()
		video_json = VideoSerializer(videos, many=True)
		return Response(video_json.data)

	def post(self, request):
		video_json = VideoSerializer(data=request.data)

		if video_json.is_valid():
			video_json.save()
			return Response(video_json.data, status=201)
		else:
			return Response(video_json.errors, status=400)


class Detailvideo(APIView):
	"""
	针对具体 ID 的视频资源进行查询、更新或删除操作。
	"""
	def get(self, request, pk):
		try:
			video = Video.objects.get(pk = pk)
			video_json = VideoSerializer(video)
			return Response(video_json.data)
		except Video.DoesNotExist:
			raise Http404

	def put(self, request, pk):
		try:
			video = Video.objects.get(pk = pk)
			video_json = VideoSerializer(video, data=request.data)
			if video_json.is_valid():
				video_json.save()
				return Response(video_json.data)
			else:
				return Response(video_json.errors, status=400)
		except Video.DoesNotExist:
			raise Http404

	def delete(self, request, pk):
		try:
			video = Video.objects.get(pk = pk)
			video.delete()
			return Response(status=204)
		except Video.DoesNotExist:
			raise Http404

