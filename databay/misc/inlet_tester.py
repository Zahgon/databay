import asyncio
import functools
import unittest
from unittest import TestCase
from unittest.mock import patch, MagicMock


from databay import Record, Update
from databay.inlets import NullInlet
from test_utils import fqname


def for_each_inlet(fn):
    """Runs the test for each inlet returned from :any:`InletTester.get_inlet`"""
    pass


class InletTester(TestCase):
    """
    Utility class used for testing concrete implementations of :any:`Inlet`.
    """

    def get_inlet(self):  # pragma: no cover
        """Implement this method to return instances of your inlet class."""
        pass

    def setUp(self):
        pass

    @for_each_inlet
    def test_new_record(self):
        """
        |decorated| :any:`for_each_inlet`

        Test creating new records and passing local metadata.
        """
        pass

    @for_each_inlet
    def test_new_record_override_global(self):
        """
        |decorated| :any:`for_each_inlet`

        Test creating new records and overriding global metadata.
        """
        pass

    @patch(fqname(Update))
    @for_each_inlet
    def test_dont_read_metadata(self, update):
        """
        |decorated| :any:`for_each_inlet`

        Test creating new records and overriding global metadata.
        """
        pass

    @for_each_inlet
    @patch(fqname(Update))
    def test_pull(self, update):
        """
        |decorated| :any:`for_each_inlet`

        Test pulling data from the inlet.
        """
        pass
