API reference
=============

The package exposes one module per topic of the book, and ``load`` for the
bundled data. Each section names its chapter.

Data
----

.. autofunction:: econts.load

.. data:: econts.SERIES
   :type: dict[str, str]

   The FRED series bundled with the package: series id to a description with
   its source, frequency and units.

.. data:: econts.DATA_DIR
   :type: pathlib.Path

   The folder that holds the bundled CSV files.

Transformations (chapter 3)
---------------------------

.. automodule:: econts.transform
   :members:
   :member-order: bysource

Aggregation (chapter 4)
-----------------------

.. automodule:: econts.aggregate
   :members:

Interpolation and disaggregation (chapter 5)
--------------------------------------------

.. automodule:: econts.disagg
   :members:

Seasonal adjustment (chapter 6)
-------------------------------

.. automodule:: econts.seasonal
   :members:

Detrending and filtering (chapter 7)
------------------------------------

.. automodule:: econts.filters
   :members:

Business cycles (chapter 9)
---------------------------

.. automodule:: econts.cycles
   :members:

Diagnostics (chapter 10)
------------------------

.. automodule:: econts.diagnostics
   :members:

Crisis dummies (chapter 11)
---------------------------

.. automodule:: econts.dummies
   :members:

Structural VARs (chapter 12)
----------------------------

.. automodule:: econts.svar
   :members:
