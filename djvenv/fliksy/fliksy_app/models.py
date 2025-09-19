from django.db import models

# Create your models here.
class register(models.Model):
    name=models.CharField(max_length=100,null=True,blank=True)
    image=models.ImageField(upload_to='profile/',default='default-avatar-icon-of-social-media-user-vector.jpg',null=True,blank=True)
    email=models.EmailField(null=True,blank=True)
    sex=models.TextField(max_length=100,null=True,blank=True)
    description=models.CharField(max_length=200,null=True,blank=True)
    phone=models.CharField(max_length=100,null=True,blank=True)
    password=models.CharField(max_length=100,null=True,blank=True)



class follow(models.Model):
    sender=models.ForeignKey(register,on_delete=models.CASCADE,null=True,blank=True,related_name='sent_requests')
    receiver =models.ForeignKey(register,on_delete=models.CASCADE,null=True,blank=True,related_name='reciver_request')
    status=models.CharField(max_length=100,null=True,blank=True)

class posts(models.Model):
    user=models.ForeignKey(register,on_delete=models.CASCADE,null=True,blank=True)
    image=models.ImageField(upload_to='images/',null=True,blank=True)
    video=models.FileField(upload_to='videos/',null=True,blank=True)
    caption=models.CharField(max_length=200,null=True,blank=True)
    created_at=models.DateTimeField(auto_now_add=True)

class like(models.Model):
    post=models.ForeignKey(posts,on_delete=models.CASCADE,null=True,blank=True,related_name='set_like')
    user=models.ForeignKey(register,on_delete=models.CASCADE,null=True,blank=True)
    
class comment(models.Model):
    user=models.ForeignKey(register,on_delete=models.CASCADE,null=True,blank=True)
    post=models.ForeignKey(posts,on_delete=models.CASCADE,null=True,blank=True,related_name='set_comment')
    comment=models.CharField(max_length=100,null=True,blank=True)

class chat(models.Model):
    sender=models.ForeignKey(register,on_delete=models.CASCADE,null=True,blank=True,related_name='sender_value')
    receiver=models.ForeignKey(register,on_delete=models.CASCADE,null=True,blank=True,related_name='receiver_value')
    message=models.CharField(max_length=200,null=True,blank=True)
    created_at=models.DateTimeField(auto_now_add=True)

class stories(models.Model):
    user=models.ForeignKey(register,on_delete=models.CASCADE,null=True,blank=True)
    file=models.FileField(upload_to='stories/')
    created_at=models.DateTimeField(auto_now_add=True)
