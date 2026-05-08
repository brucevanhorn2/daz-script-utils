"""
Tests for SetMorphSU command (set-morph)

Tests setting a single morph slider value on a DAZ Studio figure.
"""
import pytest
from argparse import Namespace
from unittest import mock
from vangard.commands.SetMorphSU import SetMorphSU


class TestSetMorphSU:
    """Test suite for SetMorphSU command"""

    @mock.patch('vangard.commands.BaseCommand.BaseCommand.exec_remote_script')
    def test_set_morph_on_selected_figure(self, mock_exec):
        """Test setting a morph on the currently selected figure"""
        args = Namespace(
            morph_name='Cheekbone Size',
            value=0.75,
            figure=None
        )

        cmd = SetMorphSU(parser=mock.Mock(), config={})
        cmd.process(args)

        mock_exec.assert_called_once()
        call_kwargs = mock_exec.call_args.kwargs
        assert call_kwargs['script_name'] == 'SetMorphSU.dsa'
        assert call_kwargs['script_vars']['morph_name'] == 'Cheekbone Size'
        assert call_kwargs['script_vars']['value'] == 0.75
        assert call_kwargs['script_vars']['figure'] is None

    @mock.patch('vangard.commands.BaseCommand.BaseCommand.exec_remote_script')
    def test_set_morph_on_named_figure(self, mock_exec):
        """Test setting a morph on a figure specified by label"""
        args = Namespace(
            morph_name='Nose Width',
            value=0.5,
            figure='Genesis 9 Female'
        )

        cmd = SetMorphSU(parser=mock.Mock(), config={})
        cmd.process(args)

        call_kwargs = mock_exec.call_args.kwargs
        assert call_kwargs['script_vars']['morph_name'] == 'Nose Width'
        assert call_kwargs['script_vars']['value'] == 0.5
        assert call_kwargs['script_vars']['figure'] == 'Genesis 9 Female'

    @mock.patch('vangard.commands.BaseCommand.BaseCommand.exec_remote_script')
    def test_set_morph_zero_value(self, mock_exec):
        """Test setting a morph to zero (reset)"""
        args = Namespace(
            morph_name='Cheekbone Size',
            value=0.0,
            figure=None
        )

        cmd = SetMorphSU(parser=mock.Mock(), config={})
        cmd.process(args)

        call_kwargs = mock_exec.call_args.kwargs
        assert call_kwargs['script_vars']['value'] == 0.0

    @mock.patch('vangard.commands.BaseCommand.BaseCommand.exec_remote_script')
    def test_set_morph_max_value(self, mock_exec):
        """Test setting a morph to maximum value"""
        args = Namespace(
            morph_name='Cheekbone Size',
            value=1.0,
            figure=None
        )

        cmd = SetMorphSU(parser=mock.Mock(), config={})
        cmd.process(args)

        call_kwargs = mock_exec.call_args.kwargs
        assert call_kwargs['script_vars']['value'] == 1.0

    @mock.patch('vangard.commands.BaseCommand.BaseCommand.exec_remote_script')
    def test_set_morph_with_spaces_in_name(self, mock_exec):
        """Test morph names that contain spaces"""
        args = Namespace(
            morph_name='Head Shape Cherokee',
            value=0.8,
            figure=None
        )

        cmd = SetMorphSU(parser=mock.Mock(), config={})
        cmd.process(args)

        call_kwargs = mock_exec.call_args.kwargs
        assert call_kwargs['script_vars']['morph_name'] == 'Head Shape Cherokee'
