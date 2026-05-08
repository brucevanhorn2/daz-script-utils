"""
Tests for SetMorphsSU command (set-morphs)

Tests setting multiple morph slider values from a JSON file.
"""
import pytest
from argparse import Namespace
from unittest import mock
from vangard.commands.SetMorphsSU import SetMorphsSU


class TestSetMorphsSU:
    """Test suite for SetMorphsSU command"""

    @mock.patch('vangard.commands.BaseCommand.BaseCommand.exec_remote_script')
    def test_set_morphs_on_selected_figure(self, mock_exec):
        """Test setting morphs from file on the currently selected figure"""
        args = Namespace(
            morphs_file='/path/to/cherokee_morphs.json',
            figure=None
        )

        cmd = SetMorphsSU(parser=mock.Mock(), config={})
        cmd.process(args)

        mock_exec.assert_called_once()
        call_kwargs = mock_exec.call_args.kwargs
        assert call_kwargs['script_name'] == 'SetMorphsSU.dsa'
        assert call_kwargs['script_vars']['morphs_file'] == '/path/to/cherokee_morphs.json'
        assert call_kwargs['script_vars']['figure'] is None

    @mock.patch('vangard.commands.BaseCommand.BaseCommand.exec_remote_script')
    def test_set_morphs_on_named_figure(self, mock_exec):
        """Test setting morphs on a figure specified by label"""
        args = Namespace(
            morphs_file='/path/to/morphs.json',
            figure='Thomas Beaumont'
        )

        cmd = SetMorphsSU(parser=mock.Mock(), config={})
        cmd.process(args)

        call_kwargs = mock_exec.call_args.kwargs
        assert call_kwargs['script_vars']['morphs_file'] == '/path/to/morphs.json'
        assert call_kwargs['script_vars']['figure'] == 'Thomas Beaumont'

    @mock.patch('vangard.commands.BaseCommand.BaseCommand.exec_remote_script')
    def test_set_morphs_windows_path(self, mock_exec):
        """Test Windows-style file paths"""
        args = Namespace(
            morphs_file='C:/Users/Test/Documents/morphs/head_shapes.json',
            figure=None
        )

        cmd = SetMorphsSU(parser=mock.Mock(), config={})
        cmd.process(args)

        call_kwargs = mock_exec.call_args.kwargs
        assert call_kwargs['script_vars']['morphs_file'] == 'C:/Users/Test/Documents/morphs/head_shapes.json'

    @mock.patch('vangard.commands.BaseCommand.BaseCommand.exec_remote_script')
    def test_set_morphs_path_with_spaces(self, mock_exec):
        """Test file paths containing spaces"""
        args = Namespace(
            morphs_file='/path with spaces/my morphs.json',
            figure=None
        )

        cmd = SetMorphsSU(parser=mock.Mock(), config={})
        cmd.process(args)

        call_kwargs = mock_exec.call_args.kwargs
        assert call_kwargs['script_vars']['morphs_file'] == '/path with spaces/my morphs.json'
