# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-normalize-url
Version:        8.1.1
Release:        %autorelease
Summary:        Normalize a URL
License:        MIT
URL:            sindresorhus/normalize-url
VCS:            git:sindresorhus/normalize-url.git
#!RemoteAsset:  sha256:65b32a6ba773c62da3322d37eb5a5a37187e54c68ab23d4c77f82c1a5346b511
Source0:        https://registry.npmjs.org/normalize-url/-/normalize-url-8.1.1.tgz
Provides:       npm(normalize-url) = 8.1.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Normalize a URL

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/normalize-url/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/normalize-url/package.json

%files
%{_prefix}/lib/node_modules/normalize-url

%changelog
%autochangelog
