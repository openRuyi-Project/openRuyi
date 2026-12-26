# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-parseurl
Version:        1.3.3
Release:        %autorelease
Summary:        parse a url with memoization
License:        MIT
URL:            pillarjs/parseurl
VCS:            git:pillarjs/parseurl.git
#!RemoteAsset:  sha256:ae5f624d964935b35028e377678e0cd7c2b38727b1e339f910bee60ea9253110
Source0:        https://registry.npmjs.org/parseurl/-/parseurl-1.3.3.tgz
Provides:       npm(parseurl) = 1.3.3
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
parse a url with memoization

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/parseurl/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/parseurl/package.json

%files
%{_prefix}/lib/node_modules/parseurl

%changelog
%autochangelog
