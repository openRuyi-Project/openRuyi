# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-responselike
Version:        4.0.2
Release:        %autorelease
Summary:        A response-like object for mocking a Node.js HTTP response stream
License:        MIT
URL:            sindresorhus/responselike
VCS:            git:sindresorhus/responselike.git
#!RemoteAsset:  sha256:713c9d66a8cc87b586ca0357866de1ea9483bbf624e31682da52039f69a9e526
Source0:        https://registry.npmjs.org/responselike/-/responselike-4.0.2.tgz
Provides:       npm(responselike) = 4.0.2
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(lowercase-keys) = 3.0.0
Requires:       npm(lowercase-keys) = 3.0.0

%description
A response-like object for mocking a Node.js HTTP response stream

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/responselike/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/responselike/package.json

%files
%{_prefix}/lib/node_modules/responselike

%changelog
%autochangelog
