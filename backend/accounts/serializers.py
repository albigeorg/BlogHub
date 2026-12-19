from django.core.exceptions import ValidationError
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers

from django.contrib.auth import get_user_model

User = get_user_model()


class RegisterSerializer(serializers.ModelSerializer):

    password = serializers.CharField(write_only=True)
    password2 = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'password2']

    def validate(self, attrs):

        password = attrs.get('password')
        password2 = attrs.get('password2')

        if password != password2:
            raise serializers.ValidationError({
                'password': 'Passwords do not match'
            })

        return attrs


    def create(self, validated_data):

        validated_data.pop('password2')

        password = validated_data.pop('password')

        user = User.objects.create_user(

            password=password,
            **validated_data
        )

        return user

class ChangePasswordSerializer(serializers.Serializer):

    old_password = serializers.CharField(write_only=True)
    new_password = serializers.CharField(write_only=True)
    confirm_password = serializers.CharField(write_only=True)

    def validate(self, attrs):

        old_password = attrs.get('old_password')
        new_password = attrs.get('new_password')
        confirm_password = attrs.get('confirm_password')

        user = self.context['request'].user

        # 1. Verify old password
        if not user.check_password(old_password):
            raise serializers.ValidationError({
                'old_password': 'Incorrect old password.'
            })

        # 2. Prevent reusing old password
        if old_password == new_password:
            raise serializers.ValidationError({
                'new_password': 'New password must be different from old password.'
            })

        # 3. Confirm new password
        if new_password != confirm_password:
            raise serializers.ValidationError({
                'confirm_password': 'New password and confirmation do not match.'
            })

        # 4. Validate password strength
        try:
            validate_password(new_password, user)
        except ValidationError as error:
            raise serializers.ValidationError({
                'new_password': list(error.messages)
            })

        return attrs