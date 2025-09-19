from django.shortcuts import render,HttpResponse,redirect,get_object_or_404
from .models import *
from django.contrib.auth import logout
from django.utils import timezone
from datetime import timedelta
from django.contrib.auth.decorators import login_required
# Create your views here.
def index(request):
    user_id=request.session.get('id')
    postss=posts.objects.exclude(user_id=user_id).order_by('-created_at')
    obj=register.objects.filter(id=user_id).first()
    cutoff = timezone.now()- timedelta(hours=24)
    following=follow.objects.filter(sender=obj,status='accepted').values_list('receiver_id', flat=True)
    storys=stories.objects.filter(user__in=following,created_at__gte=cutoff).order_by('-created_at')

  
    user_stories={}

    for i in storys:
        if i.user not in  user_stories:
            user_stories[i.user]=[]
        user_stories[i.user].append(i.file)
    
    return render(request,'index.html',{'obj':obj,'postss':postss,'user_stories':user_stories})

  
   

def registers(request):
    
    user_id=request.session.get('id')
    obj=register.objects.filter(id=user_id).first()
    if request.method=="POST":
        name=request.POST.get('name')
        email=request.POST.get('email')
        sex=request.POST.get('gender')
        phone=request.POST.get('phone')
        password=request.POST.get('password')
        obj=register.objects.create(name=name,email=email,sex=sex,phone=phone,password=password)
        if obj:
            return redirect(login)
    return render(request,'register.html',{'obj':obj})

def login(request):
    user_id=request.session.get('id')
    obj=register.objects.filter(id=user_id).first()
    if request.method=="POST":
        email=request.POST.get('email')
        password=request.POST.get('password')
        
        obj=register.objects.filter(email=email,password=password)
        if obj.exists():
            user=obj.first()
            request.session['role']='user'
            request.session['id']=user.id
            request.session['mail']=user.email
            request.session['name']=user.name
            
            return redirect(index)
        else:
            msg='invalid password or email'
            return render(request,'login.html',{'msg':msg})
    return render(request,'login.html',{'obj':obj})



def my_network(request):
    currnet_user_id=request.session.get('id')
    obj=register.objects.filter(id=currnet_user_id).first()
    if currnet_user_id:
        current_user=register.objects.get(id=currnet_user_id)
        followers=follow.objects.filter(receiver=current_user,status='pending')
        obj1=register.objects.exclude(id=currnet_user_id)
        return render(request,'user_network.html',{'followers':followers,'obj1':obj1,'obj':obj})
    return render(request,'user_network.html')

def self_view_profile(request):
    user_id=request.session.get('id')
    current_user_id=request.session.get('id')
    cuurent_user=get_object_or_404(register,id=current_user_id)
    followers=follow.objects.filter(receiver=cuurent_user,status='accepted').count()
    following=follow.objects.filter(sender=cuurent_user,status='accepted').count()
    obj=register.objects.filter(id=user_id).first()
    self_posts=posts.objects.filter(user=current_user_id)
    self_posts_count=posts.objects.filter(user=current_user_id).count()
    return render(request,'self_view_profile.html',{'obj':obj,'followers':followers,'following':following,'self_posts':self_posts,'self_posts_count':self_posts_count})

def user_profile_view(request,user_id):
    user=register.objects.filter(id=user_id).first()
    following=follow.objects.filter(sender=user,status='accepted').count()
    followers=follow.objects.filter(receiver=user,status='accepted').count()
    posts_count=posts.objects.filter(user=user).count()
    post=posts.objects.filter(user=user)    
    return render(request,'view_user_profile.html',{'user':user,'following':following,'followers':followers,'posts_count':posts_count,'post':post})

def edit_profile(request):
    user_id=request.session.get('id')
    user=register.objects.get(id=user_id)
    if request.method=='POST':
        image=request.FILES.get('image')
        name=request.POST.get('name')
        description=request.POST.get('description')
        user.name=name
        user.description=description
   
        if image:
            user.image = image

        user.save()
        return redirect(self_view_profile)

    return render(request,'edit_profile.html',{'user':user})

def log_out(request):
    logout(request)
    return redirect(index)

def send_follows(request,user_id):
    current_user=request.session.get('id')
    sender=register.objects.get(id=current_user)
    reciver=register.objects.get(id=user_id)
    
    existing_data=follow.objects.filter(sender=sender,receiver=reciver).first()
    if existing_data:
        if existing_data.status=='pending':
            return HttpResponse('request already send')
        if existing_data.status=='accepted':
            return HttpResponse('you are already a friend of him')
        if existing_data.status=='rejected':
            existing_data.status='pending'
            existing_data.save()
            return HttpResponse('request resedned')

    else:
        obj=follow.objects.create(sender=sender,receiver=reciver,status='pending')
        return redirect(my_network)

def view_following_request(request):
    currnet_user_id=request.session.get('id')
    current_user=register.objects.get(id=currnet_user_id)
    followers=follow.objects.filter(receiver=current_user,status='pending')
    return render(request,'user_network.html',{'followers':followers})

def accept(request,follow_id):
    obj=get_object_or_404(follow,id=follow_id)
    obj.status='accepted'
    obj.save()
    return redirect(my_network)

def reject(request,follow_id):
    obj=get_object_or_404(follow,id=follow_id)
    obj.status='rejected'
    obj.save()
    return redirect(my_network)

def view_followers(request):
    current_user_id=request.session.get('id')
    current_user=get_object_or_404(register,id=current_user_id)
    obj=follow.objects.filter(receiver=current_user,status='accepted')
    return render(request,'followers.html',{'obj':obj})

def view_following(request):
    current_user_id=request.session.get('id')
    current_user=get_object_or_404(register,id=current_user_id)
    following=follow.objects.filter(sender=current_user,status='accepted')
    return render(request,'following.html',{'following':following})


def add_post(request):
    current_user_id=request.session.get('id')
    obj=register.objects.filter(id=current_user_id).first()
    if not current_user_id:
        return redirect(login)
    current_user=get_object_or_404(register,id=current_user_id)
    if request.method=='POST':
        image=request.FILES.get('image')
        caption=request.POST.get('caption')
        obj=posts.objects.create(user=current_user,image=image,caption=caption)
        return redirect(index)
    return render(request,'add_post.html',{'obj':obj})


def reels(request):
    current_user_id=request.session.get('id')
    obj=register.objects.filter(id=current_user_id).first()
    if not current_user_id:
        return redirect(login)
    current_user=get_object_or_404(register,id=current_user_id)
    if request.method=="POST":
        video=request.FILES.get('video')
        caption=request.POST.get('caption')
        obj=posts.objects.create(user=current_user,video=video,caption=caption)
        return redirect(index)
    return render(request,'reels.html',{'obj':obj})


def likes(request,post_id):
    current_user_id=request.session.get('id')
    if not current_user_id:
        return redirect(login)
    current_user=get_object_or_404(register,id=current_user_id)
    post=get_object_or_404(posts,id=post_id)
    exists=like.objects.filter(post=post,user=current_user)
    if exists:
        exists.delete()
    else:
        obj=like.objects.create(post=post,user=current_user)
    return redirect(index)


def comments(request,post_id):  
    user_id=request.session.get('id')
    if not user_id:
        return redirect(login)
    obj=register.objects.filter(id=user_id).first()
    if request.method=="POST":    
        current_user_id=request.session.get('id')
        if not current_user_id:
            return redirect(login)
        current_user=get_object_or_404(register,id=current_user_id)
        post=get_object_or_404(posts,id=post_id)
        commentss=request.POST.get('comment')
        if commentss:
            obj=comment.objects.create(user=current_user,post=post,comment=commentss)
        return redirect(comments,post_id=post.id)
    post=get_object_or_404(posts,id=post_id)
    post_comments=comment.objects.filter(post=post)
    post_comments_count=comment.objects.filter(post=post).count()
    return render(request,'comment.html',{'post_comments':post_comments,'post_comments_count':post_comments_count,'obj':obj})

def get_single_post(request,post_id):
   current_post=get_object_or_404(posts,id=post_id)
   return render(request,'single_page_post.html',{'current_post':current_post})

def delete_posts(request,post_id):
    post=posts.objects.filter(id=post_id)
    if post.exists():
        post.delete()
    return redirect(self_view_profile)

        
def chat_view_users(request):
    current_user_id=request.session.get('id')
    if not current_user_id:
        return redirect(login)
    current_user=register.objects.get(id=current_user_id)
    obj=register.objects.filter(id=current_user_id).first()
    if current_user_id:
        current_user=register.objects.get(id=current_user_id)
        obj1=follow.objects.filter(sender=current_user,status='accepted')
        return render (request,'Chat_view_all.html',{'obj1':obj1,'current_user':current_user,'obj':obj})
    
    return render (request,'Chat_view_all.html')

def chats(request,user_id):
    current_user_id=request.session.get('id')
  
    current_user=get_object_or_404(register,id=current_user_id)
    reciver_ur=get_object_or_404(register,id=user_id)
    obj1=follow.objects.filter(sender=current_user,status='accepted')
    if request.method=="POST":  
        message=request.POST.get('message')
        obj=chat.objects.create(sender=current_user,receiver=reciver_ur,message=message)
        return redirect(chats,user_id=reciver_ur.id)
    message=(chat.objects.filter(sender=current_user,receiver=reciver_ur)|chat.objects.filter(receiver=current_user,sender=reciver_ur)).order_by('created_at')
    return render(request,'Chat_view_all.html',{'message':message,"current_user":current_user,'reciver_ur':reciver_ur,'obj1':obj1,})

def user_single_post(request,post_id):
   current_post=get_object_or_404(posts,id=post_id)
   return render(request,'user_post_single.html',{'current_post':current_post})

def users_followers(request,user_id):
    user=get_object_or_404(register,id=user_id)
    followers=follow.objects.filter(receiver=user,status='accepted')
    return render(request,'followers.html',{'followers':followers})

def users_following(request,user_id):
    user=get_object_or_404(register,id=user_id)
    followings=follow.objects.filter(sender=user,status='accepted')
    return render(request,'following.html',{'followings':followings})


def upload_story(request):
    current_user_id=request.session.get('id')
    current_user=get_object_or_404(register,id=current_user_id)
    if request.method=='POST':
        file=request.FILES.get('file')
        obj=stories.objects.create(user=current_user,file=file)
        return redirect(index)
    return render(request,'add_story.html')


def view_story(request,user_id,index=0):
    user=get_object_or_404(register,id=user_id)
    cutoff = timezone.now()- timedelta(hours=24)
    storys=stories.objects.filter(created_at__gte=cutoff,user=user).order_by('-created_at')
    storie_count=storys.count()
    current_user_id=request.session.get('id')
    current_user=get_object_or_404(register,id=current_user_id)
    current_user_story=stories.objects.filter(created_at__gte=cutoff,user=current_user).order_by('-created_at')

    if storie_count==0:
        return render( request,'story_view.html')
    
    story=storys[index]
    if story.file.name.lower().endswith(('.mov','.mp4')):
        story_type='video'
    else:
        story_type='image'
    return render(request,'story_view.html',{'story':story,'user':user,'story_type':story_type,'index':index,'storie_count':storie_count,'current_user_story':current_user_story})


    