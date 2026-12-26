# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-argparse
Version:        2.0.1
Release:        %autorelease
Summary:        CLI arguments parser. Native port of python's argparse.
License:        Python-2.0
URL:            nodeca/argparse
VCS:            git:nodeca/argparse.git
#!RemoteAsset:  sha256:64ed57cef0438a88615bd852c77ebc4fd5d148d7c0cea0809e09a494c640d50b
Source0:        https://registry.npmjs.org/argparse/-/argparse-2.0.1.tgz
Provides:       npm(argparse) = 2.0.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
CLI arguments parser. Native port of python's argparse.

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/argparse/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/argparse/package.json

%files
%{_prefix}/lib/node_modules/argparse

%changelog
%autochangelog
