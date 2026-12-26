# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-minisearch
Version:        7.3.0
Release:        %autorelease
Summary:        Tiny but powerful full-text search engine for browser and Node
License:        MIT
URL:            https://github.com/lucaong/minisearch
VCS:            git:https://github.com/lucaong/minisearch.git
#!RemoteAsset:  sha256:58127b72b0d21e96073792168dfaec13d6a14619d596692b11a662dd2ac78210
Source0:        https://registry.npmjs.org/minisearch/-/minisearch-7.3.0.tgz
Provides:       npm(minisearch) = 7.3.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Tiny but powerful full-text search engine for browser and Node

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/minisearch/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/minisearch/package.json

%files
%{_prefix}/lib/node_modules/minisearch

%changelog
%autochangelog
