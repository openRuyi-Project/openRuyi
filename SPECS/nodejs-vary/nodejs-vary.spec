# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-vary
Version:        1.1.2
Release:        %autorelease
Summary:        Manipulate the HTTP Vary header
License:        MIT
URL:            jshttp/vary
VCS:            git:jshttp/vary.git
#!RemoteAsset:  sha256:31cc1e80f2dc546b8123f785cda18f8f2b490e1192eff0792902130f4771df44
Source0:        https://registry.npmjs.org/vary/-/vary-1.1.2.tgz
Provides:       npm(vary) = 1.1.2
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Manipulate the HTTP Vary header

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/vary/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/vary/package.json

%files
%{_prefix}/lib/node_modules/vary

%changelog
%autochangelog
