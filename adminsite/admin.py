from django.contrib import admin
from .models import Course, Instructor, Lesson

# 1. Define the Inline class 
class LessonInline(admin.StackedInline):
    model = Lesson
    extra = 5

# 2. Define the Admin classes
class CourseAdmin(admin.ModelAdmin):
    fields = ['pub_date', 'name', 'description']
    inlines = [LessonInline]  

class InstructorAdmin(admin.ModelAdmin):
    fields = ['user', 'full_time']

# 3. Register the models at the BOTTOM
admin.site.register(Course, CourseAdmin)
admin.site.register(Instructor, InstructorAdmin)

