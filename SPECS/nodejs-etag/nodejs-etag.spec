# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-etag
Version:        1.8.1
Release:        %autorelease
Summary:        Create simple HTTP ETags
License:        MIT
URL:            jshttp/etag
VCS:            git:jshttp/etag.git
#!RemoteAsset:  sha256:7d536e930e11d30a26a0c365276f838130d9f155f189025f330869b77927c4c4
Source0:        https://registry.npmjs.org/etag/-/etag-1.8.1.tgz
Provides:       npm(etag) = 1.8.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Create simple HTTP ETags

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/etag/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/etag/package.json

%files
%{_prefix}/lib/node_modules/etag

%changelog
%autochangelog
