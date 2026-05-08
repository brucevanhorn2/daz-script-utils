"""
Tests for ConfigureLightSU command (configure-light)

Tests adding and configuring Iray lights in a DAZ Studio scene.
"""
import pytest
from argparse import Namespace
from unittest import mock
from vangard.commands.ConfigureLightSU import ConfigureLightSU


class TestConfigureLightSU:
    """Test suite for ConfigureLightSU command"""

    @mock.patch('vangard.commands.BaseCommand.BaseCommand.exec_remote_script')
    def test_configure_light_defaults(self, mock_exec):
        """Test creating a light with all default values"""
        args = Namespace(
            name='Vangard Light',
            type='distant',
            color_temp=5500,
            intensity=1.0,
            azimuth=0.0,
            altitude=45.0,
            replace=False
        )

        cmd = ConfigureLightSU(parser=mock.Mock(), config={})
        cmd.process(args)

        mock_exec.assert_called_once()
        call_kwargs = mock_exec.call_args.kwargs
        assert call_kwargs['script_name'] == 'ConfigureLightSU.dsa'
        assert call_kwargs['script_vars']['name'] == 'Vangard Light'
        assert call_kwargs['script_vars']['type'] == 'distant'
        assert call_kwargs['script_vars']['color_temp'] == 5500
        assert call_kwargs['script_vars']['intensity'] == 1.0
        assert call_kwargs['script_vars']['replace'] is False

    @mock.patch('vangard.commands.BaseCommand.BaseCommand.exec_remote_script')
    def test_configure_spot_light(self, mock_exec):
        """Test creating a spot light"""
        args = Namespace(
            name='Key Light',
            type='spot',
            color_temp=5500,
            intensity=3.0,
            azimuth=45.0,
            altitude=60.0,
            replace=False
        )

        cmd = ConfigureLightSU(parser=mock.Mock(), config={})
        cmd.process(args)

        call_kwargs = mock_exec.call_args.kwargs
        assert call_kwargs['script_vars']['type'] == 'spot'
        assert call_kwargs['script_vars']['name'] == 'Key Light'
        assert call_kwargs['script_vars']['intensity'] == 3.0

    @mock.patch('vangard.commands.BaseCommand.BaseCommand.exec_remote_script')
    def test_configure_point_light(self, mock_exec):
        """Test creating a point light"""
        args = Namespace(
            name='Fill Light',
            type='point',
            color_temp=3200,
            intensity=0.5,
            azimuth=180.0,
            altitude=30.0,
            replace=False
        )

        cmd = ConfigureLightSU(parser=mock.Mock(), config={})
        cmd.process(args)

        call_kwargs = mock_exec.call_args.kwargs
        assert call_kwargs['script_vars']['type'] == 'point'
        assert call_kwargs['script_vars']['color_temp'] == 3200

    @mock.patch('vangard.commands.BaseCommand.BaseCommand.exec_remote_script')
    def test_configure_light_with_replace(self, mock_exec):
        """Test replacing an existing light"""
        args = Namespace(
            name='Sun',
            type='distant',
            color_temp=5800,
            intensity=2.0,
            azimuth=90.0,
            altitude=45.0,
            replace=True
        )

        cmd = ConfigureLightSU(parser=mock.Mock(), config={})
        cmd.process(args)

        call_kwargs = mock_exec.call_args.kwargs
        assert call_kwargs['script_vars']['replace'] is True
        assert call_kwargs['script_vars']['name'] == 'Sun'

    @mock.patch('vangard.commands.BaseCommand.BaseCommand.exec_remote_script')
    def test_configure_morning_light(self, mock_exec):
        """Test simulating warm morning light (low altitude, warm color temp)"""
        args = Namespace(
            name='Morning Sun',
            type='distant',
            color_temp=3800,
            intensity=1.5,
            azimuth=90.0,
            altitude=15.0,
            replace=False
        )

        cmd = ConfigureLightSU(parser=mock.Mock(), config={})
        cmd.process(args)

        call_kwargs = mock_exec.call_args.kwargs
        assert call_kwargs['script_vars']['color_temp'] == 3800
        assert call_kwargs['script_vars']['altitude'] == 15.0
        assert call_kwargs['script_vars']['azimuth'] == 90.0
