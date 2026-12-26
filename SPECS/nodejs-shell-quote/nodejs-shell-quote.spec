# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-shell-quote
Version:        1.12.0
Release:        %autorelease
Summary:        quote and parse shell commands
License:        MIT
URL:            http://github.com/ljharb/shell-quote
VCS:            git:http://github.com/ljharb/shell-quote.git
#!RemoteAsset:  sha256:0e0e4812f0ec428815a6ac4f76c60ecafc33e9c4af416fc17a5b9952aa2ba569
Source0:        https://registry.npmjs.org/shell-quote/-/shell-quote-1.12.0.tgz
Provides:       npm(shell-quote) = 1.12.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
quote and parse shell commands

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/shell-quote/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/shell-quote/package.json

%files
%{_prefix}/lib/node_modules/shell-quote

%changelog
%autochangelog
