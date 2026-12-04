# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           hey
%define go_import_path  github.com/rakyll/hey

Name:           hey
Version:        0.1.5
Release:        %autorelease
Summary:        HTTP load generator command-line tool and library
License:        Apache-2.0
URL:            https://github.com/rakyll/hey
#!RemoteAsset:  sha256:f678bc0f07c62a6513726298873940b70099aa85244efa813f6a0d925092ffe9
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golang

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(golang.org/x/text)

%description
hey is a tiny program that sends some load to a web application and reports
latency histograms and throughput statistics.

%package     -n go-github-rakyll-hey
Summary:        Go source for %{name}
BuildArch:      noarch
Provides:       go(github.com/rakyll/hey) = %{version}
Requires:       go(golang.org/x/net)
Requires:       go(golang.org/x/text)

%description -n go-github-rakyll-hey
This package provides the reusable Go source library for %{name}.

%prep -a
rm -rf vendor

%install -a
rm -f %{_name}
%buildsystem_golangmodules_install

%check -a
%{buildroot}%{_bindir}/%{_name} -h >/dev/null 2>&1 || true

%files
%doc README.md
%license LICENSE
%{_bindir}/%{_name}

%files -n go-github-rakyll-hey
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
