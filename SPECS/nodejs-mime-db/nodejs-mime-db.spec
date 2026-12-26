# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-mime-db
Version:        1.54.0
Release:        %autorelease
Summary:        Media Type Database
License:        MIT
URL:            jshttp/mime-db
VCS:            git:jshttp/mime-db.git
#!RemoteAsset:  sha256:e2ddf8232e4059a3065ace16e68d5efbe003f0812433c47f9bcb6f7fc2650e99
Source0:        https://registry.npmjs.org/mime-db/-/mime-db-1.54.0.tgz
Provides:       npm(mime-db) = 1.54.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Media Type Database

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/mime-db/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/mime-db/package.json

%files
%{_prefix}/lib/node_modules/mime-db

%changelog
%autochangelog
