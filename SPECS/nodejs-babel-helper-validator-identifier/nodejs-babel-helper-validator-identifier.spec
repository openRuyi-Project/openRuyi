# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-babel-helper-validator-identifier
Version:        7.29.20
Release:        %autorelease
Summary:        Validate identifier/keywords name
License:        MIT
URL:            https://github.com/babel/babel
VCS:            git:https://github.com/babel/babel.git
#!RemoteAsset:  sha256:5351454fe70dd7a15d78ecb9b01344c9caa665cbc50a14628fd33fceb767f59e
Source0:        https://registry.npmjs.org/@babel/helper-validator-identifier/-/helper-validator-identifier-7.29.20.tgz
Provides:       npm(@babel/helper-validator-identifier) = 7.29.20
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Validate identifier/keywords name

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@babel
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@babel/helper-validator-identifier/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@babel/helper-validator-identifier/package.json

%files
%{_prefix}/lib/node_modules/@babel/helper-validator-identifier

%changelog
%autochangelog
