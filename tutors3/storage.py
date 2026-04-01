"""
Custom S3 storage backends for partner/organization assets
"""
from storages.backends.s3boto3 import S3Boto3Storage


class PartnerLogoStorage(S3Boto3Storage):
    """
    Custom S3 storage backend for partner and organization logos.
    Configured via PARTNER_LOGO_BACKEND settings.
    """
    pass


class CenterLogoStorage(S3Boto3Storage):
    """
    Custom S3 storage backend for center logos.
    Configured via CENTER_LOGO_BACKEND settings.
    """
    pass


class CourseCreatorStorage(S3Boto3Storage):
    """
    Custom S3 storage backend for course creator profile pictures.
    Configured via COURSE_CREATOR_STORAGE_BACKEND settings.
    """
    pass
