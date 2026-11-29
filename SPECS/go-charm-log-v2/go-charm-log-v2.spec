# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           log
%define go_import_path  charm.land/log/v2

Name:           go-charm-log-v2
Version:        2.0.0
Release:        %autorelease
Summary:        Minimal, colorful structured logging library for Go (v2)
License:        MIT
URL:            https://github.com/charmbracelet/log
#!RemoteAsset:  sha256:a9dc8c61cea2b63b6f4514e14a8cdad922be32e42bf704a2d23bdc17e071d208
Source0:        https://github.com/charmbracelet/log/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

# Skip caller-path tests that hardcode "log/" as the parent directory while GOPATH places the v2 module under "v2/".
BuildOption(check):  -skip '^(TestJsonCaller|TestCallerFormatter|TestDebugf|TestStdLog_writer|TestTextCaller|TestTextHelper)$'

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(charm.land/lipgloss/v2)
BuildRequires:  go(github.com/charmbracelet/colorprofile)
BuildRequires:  go(github.com/go-logfmt/logfmt)
BuildRequires:  go(github.com/stretchr/testify)
BuildRequires:  go(golang.org/x/exp)

Provides:       go(charm.land/log/v2) = %{version}

Requires:       go(charm.land/lipgloss/v2)
Requires:       go(github.com/charmbracelet/colorprofile)
Requires:       go(github.com/go-logfmt/logfmt)
Requires:       go(golang.org/x/exp)

%description
Charm Log v2 is a colorful, human-readable structured logger for Go that
supports logfmt, JSON, Lip Gloss styling, and log/slog compatibility.

%prep -a
# Remove standalone demo module under examples/.
rm -rf examples

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
