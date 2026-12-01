# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-serial
%define go_import_path  go.bug.st/serial

Name:           go-bug-st-serial
Version:        1.6.2
Release:        %autorelease
Summary:        Serial port access for Go
License:        BSD-3-Clause
URL:            https://github.com/bugst/go-serial
#!RemoteAsset:  sha256:90ff300b680ae215fd522b3d921091ca522ff597a09bd920ed5674be1dadd8a2
Source0:        %{url}/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Keep example names aligned with the public Port interface.
Patch2000:      2000-name-examples-after-public-api.patch

BuildRequires:  go
BuildRequires:  go-rpm-macros
# Upstream Linux tests create paired pseudoterminals with socat.
BuildRequires:  socat
BuildRequires:  go(github.com/creack/goselect)
BuildRequires:  go(github.com/stretchr/testify/require)
BuildRequires:  go(golang.org/x/sys/unix)

Provides:       go(%{go_import_path}) = %{version}

Requires:       go(github.com/creack/goselect)
Requires:       go(golang.org/x/sys/unix)

%description
Serial provides serial port configuration, input and output, and
port enumeration on supported operating systems.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
