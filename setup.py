from setuptools import setup
from setuptools.command.bdist_wheel import bdist_wheel
from setuptools.dist import Distribution


class BinaryDistribution(Distribution):
    """The wheel contains Postgres binaries, so it is specific to a platform."""

    def has_ext_modules(self):
        return True


class PlatformWheel(bdist_wheel):
    """Nothing in the wheel links against Python, so one wheel works for every Python 3."""

    def get_tag(self):
        _, _, platform = super().get_tag()
        return "py3", "none", platform


setup(distclass=BinaryDistribution, cmdclass={"bdist_wheel": PlatformWheel})
