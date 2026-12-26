# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-json-bigint
Version:        1.0.0
Release:        %autorelease
Summary:        JSON.parse with bigints support
License:        MIT
URL:            https://github.com/github.com:sidorares/json-bigint
VCS:            git:https://github.com/github.com:sidorares/json-bigint.git
#!RemoteAsset:  sha256:93b3ed69c1e62571eee8a46c1d945f899cd1d3a6bae864690e0f4de71aa9fad4
Source0:        https://registry.npmjs.org/json-bigint/-/json-bigint-1.0.0.tgz
Provides:       npm(json-bigint) = 1.0.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(bignumber.js) = 9.3.1
Requires:       npm(bignumber.js) = 9.3.1

%description
JSON.parse with bigints support

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/json-bigint/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/json-bigint/package.json

%files
%{_prefix}/lib/node_modules/json-bigint

%changelog
%autochangelog
