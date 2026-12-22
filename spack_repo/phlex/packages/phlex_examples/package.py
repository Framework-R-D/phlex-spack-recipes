# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *
from spack_repo.fnal_art.packages.fnal_github_package.package import *


class PhlexExamples(CMakePackage, FnalGithubPackage):
    """Examples that make use of the Phlex data-processing framework"""

    git = "https://github.com/Framework-R-D/phlex-examples"
    version_patterns = ["v0.5.0"]

    maintainers("knoepfel")

    license("Apache-2.0")

    # Development version
    version("develop", branch="main", get_full_repo=True)

    # Released versions
    version("0.5.0", sha256="441ed16089029575a092e45fc7a0f7456089bf5f04ee61d38b6105cc91b42f08")

    cxxstd_variant("20", "23", default="20", sticky=True)

    depends_on("cxx", type="build")
    depends_on("phlex")
    depends_on("phlex@0.5.0", when="@0.5.0:")

    def cmake_args(self):
        return []

    def setup_run_environment(self, env):
        env.prepend_path("PHLEX_PLUGIN_PATH", self.prefix.lib)
