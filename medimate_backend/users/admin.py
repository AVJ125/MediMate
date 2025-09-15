from django.contrib import admin
from .models import Doctor,Patient
# Register your models here.
class DoctorAdmin(admin.ModelAdmin):
    list_display=('user','speciality','get_patients',)
    def get_patients(self, obj):
            # Return a comma-separated list of patient usernames
            return ", ".join([p.user.username for p in obj.patients.all()])
    get_patients.short_description = "Patients"
    def has_add_permission(self, request):
        return request.user.is_superuser
    

    def has_change_permission(self, request, obj = None):
        return request.user.is_superuser
    def has_delete_permission(self, request, obj = None):
        return request.user.is_superuser
    


class PatientAdmin(admin.ModelAdmin):
    list_display=('user',)

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.is_superuser:
            return qs  # Superuser sees all patients
        if hasattr(request.user, "doctor"):
            # Doctor only sees their own patients
            return qs.filter(doctors=request.user.doctor)
        return qs.none()  # Patients see nothing (shouldn’t log in)

    def has_add_permission(self, request):
        # Superuser and Doctors can add patients
        return request.user.is_superuser or hasattr(request.user, "doctor")

    def has_change_permission(self, request, obj=None):
        # Doctor can change only their own patients
        if request.user.is_superuser:
            return True
        if hasattr(request.user, "doctor") and obj:
            return request.user.doctor in obj.doctors.all()
        return False

    def has_delete_permission(self, request, obj=None):
        # Same logic as change
        return self.has_change_permission(request, obj)


admin.site.register(Doctor, DoctorAdmin)
admin.site.register(Patient, PatientAdmin)