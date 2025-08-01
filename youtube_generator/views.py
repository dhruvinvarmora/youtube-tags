from django.shortcuts import render
from django.views import View 
from django.conf import settings
from youtube_generator.generator  import YouTubeContentGenerator  

class HomeView(View):
    template_name = 'youtube_generator/index.html'
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.content_generator = YouTubeContentGenerator()
    
    def get(self, request, *args, **kwargs):
        return render(request, self.template_name)
    
    def post(self, request, *args, **kwargs):
        keyword = self.request.POST.get('keyword', '').strip()
        if keyword:
            print('keyword: ', keyword)
            try:
                content_data = self.content_generator.generate_youtube_content(keyword)
                print('content_data: ', content_data)
                context = {
                    'keyword': keyword,
                    'title': content_data['title'],
                    'description': content_data['description'],
                    'tags': content_data['tags'],
                    'generated': True
                }
            except Exception as e:
                context = {
                    'error': f"An error occurred: {str(e)}",
                    'generated': False
                }
        else:
            context = {
                'error': "Please enter a keyword",
                'generated': False
            }
        
        return render(request, self.template_name, context)