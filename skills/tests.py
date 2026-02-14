from django.test import TestCase
from django.contrib.auth.models import User
from .models import Skill, Profile, Comment, Like
from django.core.files.uploadedfile import SimpleUploadedFile

class SkillModelTest(TestCase):

    def setUp(self):
        # Create a test user
        self.user = User.objects.create_user(username='testuser', password='password123')

    def test_profile_auto_created(self):
        """Test that Profile is auto-created when a User is created"""
        profile = Profile.objects.get(user=self.user)
        self.assertIsNotNone(profile)
        self.assertEqual(profile.points, 0)

    def test_create_skill(self):
        """Test creating a Skill"""
        skill = Skill.objects.create(
            creator=self.user,
            title='Test Skill',
            description='This is a test skill.',
            category='coding'
        )
        self.assertEqual(skill.creator.username, 'testuser')
        self.assertEqual(skill.title, 'Test Skill')
        self.assertEqual(skill.total_likes(), 0)
        self.assertEqual(skill.total_comments(), 0)

    def test_skill_with_image_and_video(self):
        """Test Skill with uploaded image and video"""
        image = SimpleUploadedFile("test_image.jpg", b"file_content", content_type="image/jpeg")
        video = SimpleUploadedFile("test_video.mp4", b"file_content", content_type="video/mp4")

        skill = Skill.objects.create(
            creator=self.user,
            title='Media Skill',
            description='Skill with media',
            category='music',
            image=image,
            video=video
        )

        self.assertTrue(skill.image)
        self.assertTrue(skill.video)

    def test_comment_like(self):
        """Test adding comments and likes"""
        skill = Skill.objects.create(
            creator=self.user,
            title='Comment Skill',
            description='Testing comments and likes',
            category='art'
        )

        # Add comment
        comment = Comment.objects.create(
            skill=skill,
            user=self.user,
            content='Great skill!'
        )
        self.assertEqual(skill.total_comments(), 1)
        self.assertEqual(comment.content, 'Great skill!')

        # Add like
        like = Like.objects.create(skill=skill, user=self.user)
        self.assertEqual(skill.total_likes(), 1)

    def test_unique_like_constraint(self):
        """Test that a user cannot like the same skill twice"""
        skill = Skill.objects.create(
            creator=self.user,
            title='Unique Like Skill',
            description='Testing unique like',
            category='coding'
        )

        Like.objects.create(skill=skill, user=self.user)

        with self.assertRaises(Exception):
            # Attempt to like again should fail
            Like.objects.create(skill=skill, user=self.user)
