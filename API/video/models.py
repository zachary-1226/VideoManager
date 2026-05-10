from django.db import models

# 核心视频数据模型

class Video(models.Model):

	title = models.CharField(max_length=50)
	description = models.TextField()
	slug = models.SlugField(max_length=50)
	created_at = models.DateTimeField(auto_now=True)

	def __str__(self):
		return self.title