# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-quick-lru
Version:        5.1.1
Release:        %autorelease
Summary:        Simple “Least Recently Used” (LRU) cache
License:        MIT
URL:            sindresorhus/quick-lru
VCS:            git:sindresorhus/quick-lru.git
#!RemoteAsset:  sha256:a4c9119ebfd57f37875730f9f135459a54115b6588d81272e4910d9696221d8a
Source0:        https://registry.npmjs.org/quick-lru/-/quick-lru-5.1.1.tgz
Provides:       npm(quick-lru) = 5.1.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Simple “Least Recently Used” (LRU) cache

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/quick-lru/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/quick-lru/package.json

%files
%{_prefix}/lib/node_modules/quick-lru

%changelog
%autochangelog
