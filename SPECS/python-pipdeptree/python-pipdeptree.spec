# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: yyjeqhc <jialin.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global srcname pipdeptree

Name:           python-%{srcname}
Version:        4.2.18
Release:        %autorelease
Summary:        Command line utility to show dependency tree of packages
License:        MIT
URL:            https://github.com/naiquevin/pipdeptree
#!RemoteAsset:  sha256:e83273dab1dc34c2f09a0d9485b73953e85199d1a0ec5f9efc827d1343c07b67
Source0:        https://files.pythonhosted.org/packages/source/p/%{srcname}/%{srcname}-%{version}.tar.gz
BuildSystem:    pyproject

# For us easy to build
Patch2000:      2000-Remove-dev-dependencies.patch
Patch2001:      2001-Build-Rust-offline-without-cargo.lock.patch
# TODO: Remove this once we have rust >=1.100
Patch2002:      2002-Remove-pinned-rust-version.patch
Patch2003:      2003-Replace-Vec-from_fn-with-iterator-collect-for-Rust-1.patch

BuildOption(install):  -l %{srcname}

BuildRequires:  pyproject-rpm-macros
BuildRequires:  pkgconfig(python3)
BuildRequires:  python3dist(pip)
BuildRequires:  python3dist(nab)
BuildRequires:  python3dist(nab-index)
BuildRequires:  python3dist(nab-markersets)
BuildRequires:  python3dist(nab-project)
BuildRequires:  python3dist(nab-provider)
BuildRequires:  python3dist(nab-resolver)
BuildRequires:  python3dist(pytest)
BuildRequires:  python3dist(pytest-mock)
BuildRequires:  python3dist(virtualenv)
# Rust
BuildRequires:  rust
BuildRequires:  rust-rpm-macros
BuildRequires:  crate(anstyle-1/default) >= 1.0.14
BuildRequires:  crate(clap-4/default) >= 4.6.1
BuildRequires:  crate(clap-4/derive) >= 4.6.1
BuildRequires:  crate(clap-4/string) >= 4.6.1
BuildRequires:  crate(csv-1/default) >= 1.4.0
BuildRequires:  crate(cyclonedx-bom-0.9/default) >= 0.9.0
BuildRequires:  crate(dunce-1/default) >= 1.0.5
BuildRequires:  crate(glob-0.3/default) >= 0.3.3
BuildRequires:  crate(pep508-rs-0.9/default) >= 0.9.2
BuildRequires:  crate(percent-encoding-2/default) >= 2.3.2
BuildRequires:  crate(pyo3-0.30/abi3-py311) >= 0.30.1
BuildRequires:  crate(pyo3-0.30/default) >= 0.30.1
BuildRequires:  crate(pyo3-0.30/extension-module) >= 0.30.1
BuildRequires:  crate(pyo3-0.30/generate-import-lib) >= 0.30.1
BuildRequires:  crate(rayon-1/default) >= 1.12.0
BuildRequires:  crate(rustc-hash-2/default) >= 2.1.3
BuildRequires:  crate(serde-1/default) >= 1.0.228
BuildRequires:  crate(serde-1/derive) >= 1.0.228
BuildRequires:  crate(serde-json-1/default) >= 1.0.150
BuildRequires:  crate(serde-json-1/preserve-order) >= 1.0.150
BuildRequires:  crate(tempfile-3/default) >= 3.27.0
BuildRequires:  crate(textwrap-0.16/unicode-width) >= 0.16.4
BuildRequires:  crate(thiserror-2/default) >= 2.0.18
BuildRequires:  crate(toml-1/default) >= 1.1.2
BuildRequires:  crate(url-2/default) >= 2.5.8
# For tests
BuildRequires:  git-core

Provides:       python3-%{srcname} = %{version}-%{release}
Provides:       python3-%{srcname}%{?_isa} = %{version}-%{release}
%python_provide python3-%{srcname}

%description
pipdeptree is a command line utility for displaying the installed python
packages in form of a dependency tree. It works for packages installed
globally on a machine as well as in a virtualenv.

%prep -a
%rust_setup_registry
rm -f Cargo.lock

%generate_buildrequires
%pyproject_buildrequires -p

%check -a
# Skip tests that require the external graphviz (dot) binary
%pytest -vvv -k "not test_cli_graphviz_binary and not test_cli_graphviz_text_terminal"

%files -f %{pyproject_files}
%doc README.md
%license LICENSE
%{_bindir}/pipdeptree

%changelog
%autochangelog
