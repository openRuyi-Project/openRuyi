# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-base64-js
Version:        1.5.1
Release:        %autorelease
Summary:        Base64 encoding/decoding in pure JS
License:        MIT
URL:            https://github.com/beatgammit/base64-js
VCS:            git:https://github.com/beatgammit/base64-js.git
#!RemoteAsset:  sha256:6dbd58a977f3ab03d7872c6dc7659f377cea3908be06390d12dbd56a9529da26
Source0:        https://registry.npmjs.org/base64-js/-/base64-js-1.5.1.tgz
Provides:       npm(base64-js) = 1.5.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Base64 encoding/decoding in pure JS

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/base64-js/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/base64-js/package.json

%files
%{_prefix}/lib/node_modules/base64-js

%changelog
%autochangelog
