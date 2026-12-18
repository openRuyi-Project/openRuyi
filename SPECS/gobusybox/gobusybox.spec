# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           gobusybox
%define go_import_path  github.com/u-root/gobusybox
%define commit_id       2e884e4509c722a97c0ec87b1835966eb1a4ad1a

# Only src is a distributed library; the other modules are build fixtures.
%global go_test_include_glob github.com/u-root/gobusybox/src/*

Name:           gobusybox
Version:        0+git20250101.2e884e4
Release:        %autorelease
Summary:        Build multicall binaries from Go commands
License:        BSD-3-Clause
URL:            https://github.com/u-root/gobusybox
#!RemoteAsset:  sha256:bc8e0e42deae4574f0bee927208a206eded9b7c7429f33eee7f74f94ec1e01e5
Source0:        %{url}/archive/%{commit_id}.tar.gz#/%{_name}-%{version}.tar.gz
# Official modules used only by the cross-module resolution fixtures.
#!RemoteAsset:  sha256:161da1394da9acd96f69957620db630ce086f71bef62785bad4a82884eee9b77
Source1:        https://github.com/u-root/u-root/archive/v0.16.0.tar.gz#/u-root-0.16.0.tar.gz
#!RemoteAsset:  sha256:bd011ad5b3b0b2801945ad36f518df601961afc060a83369a597e7fc6a1267a4
Source2:        https://github.com/hugelgupf/p9/archive/v0.2.0.tar.gz#/p9-0.2.0.tar.gz
BuildSystem:    golang

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  python3
BuildRequires:  go(github.com/hugelgupf/socketpair)
BuildRequires:  go(github.com/insomniacslk/dhcp)
BuildRequires:  go(github.com/vishvananda/netlink)
BuildRequires:  go(google.golang.org/grpc)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(github.com/dustin/go-humanize)
BuildRequires:  go(github.com/hashicorp/go-version)
BuildRequires:  go(github.com/u-root/uio)
BuildRequires:  go(golang.org/x/exp)
BuildRequires:  go(golang.org/x/tools)
BuildRequires:  go(mvdan.cc/sh/v3)

Requires:       go

%description
Gobusybox provides source analysis and build support for combining
multiple Go commands into a single multicall binary.

# Keep the sibling test and vendortest modules as fixtures for the src tests.

%package     -n go-github-u-root-gobusybox
Summary:        Go source for gobusybox
BuildArch:      noarch
Provides:       go(%{go_import_path}/src) = %{version}

Requires:       go(github.com/dustin/go-humanize)
Requires:       go(github.com/hashicorp/go-version)
Requires:       go(github.com/u-root/uio)
Requires:       go(golang.org/x/exp)
Requires:       go(golang.org/x/tools)
Requires:       go(mvdan.cc/sh/v3)

%description -n go-github-u-root-gobusybox
Gobusybox provides source analysis and build support for combining
multiple Go commands into a single multicall binary.

# Keep the sibling test and vendortest modules as fixtures for the src tests.

%build
%go_common
export GOTOOLCHAIN=local
install -d %{_builddir}/image-tools-bin
go build -v -buildmode=pie -trimpath -o %{_builddir}/image-tools-bin/gencmddeps %{go_import_path}/src/cmd/gencmddeps
go build -v -buildmode=pie -trimpath -o %{_builddir}/image-tools-bin/goanywhere %{go_import_path}/src/cmd/goanywhere
go build -v -buildmode=pie -trimpath -o %{_builddir}/image-tools-bin/makebb %{go_import_path}/src/cmd/makebb
go build -v -buildmode=pie -trimpath -o %{_builddir}/image-tools-bin/makebbmain %{go_import_path}/src/cmd/makebbmain
go build -v -buildmode=pie -trimpath -o %{_builddir}/image-tools-bin/rewritepkg %{go_import_path}/src/cmd/rewritepkg

%install
install -d %{buildroot}%{_bindir}
install -m 0755 %{_builddir}/image-tools-bin/* %{buildroot}%{_bindir}/
install -d %{buildroot}%{go_sys_gopath}/%{go_import_path}
cp -a src %{buildroot}%{go_sys_gopath}/%{go_import_path}/
%go_generate_provides

%check
%{buildroot}%{_bindir}/gencmddeps -h
%{buildroot}%{_bindir}/goanywhere -h
%{buildroot}%{_bindir}/makebb -h
%{buildroot}%{_bindir}/makebbmain -h
%{buildroot}%{_bindir}/rewritepkg -h
export GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off GOFLAGS=-mod=mod
# Supply real command sources for the cross-module resolution tests offline.
install -d %{_builddir}/fixture-modules/u-root %{_builddir}/fixture-modules/p9
tar -xf %{SOURCE1} --strip-components=1 -C %{_builddir}/fixture-modules/u-root
tar -xf %{SOURCE2} --strip-components=1 -C %{_builddir}/fixture-modules/p9
python3 - <<'PYTEST'
from pathlib import Path
import re
modules = {}
for manifest in Path('%{go_sys_gopath}').rglob('go.mod'):
    match = re.search(r'^module\s+([^\s]+)', manifest.read_text(), re.M)
    if match:
        modules[match[1].strip('"')] = manifest.parent
fixtures = Path('%{_builddir}/fixture-modules')
for module, path in [('github.com/u-root/u-root', fixtures / 'u-root'),
                     ('github.com/hugelgupf/p9', fixtures / 'p9')]:
    modules[module] = path
    # Resolve the fixture's imports against installed distribution modules.
    # Its original lockfile describes other commands outside this test scope.
    (path / 'go.mod').write_text('module ' + module + '\n\ngo 1.27.0\n')
for manifest in [Path('src/go.mod'), Path('test/resolve-modules/go.mod')]:
    with manifest.open('a') as stream:
        stream.write('\nreplace (\n')
        for module, path in sorted(modules.items()):
            stream.write(module + ' => ' + str(path) + '\n')
        stream.write(')\n')
PYTEST

# Refresh canonical sources after preparing the offline module fixtures.
%buildsystem_golangmodules_check

%files
%doc README.md
%license LICENSE
%{_bindir}/gencmddeps
%{_bindir}/goanywhere
%{_bindir}/makebb
%{_bindir}/makebbmain
%{_bindir}/rewritepkg

%files -n go-github-u-root-gobusybox
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
