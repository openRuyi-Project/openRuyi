# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-hosted-git-info
Version:        9.0.3
Release:        %autorelease
Summary:        Provides metadata and conversions from repository urls for GitHub, Bitbucket and GitLab
License:        ISC
URL:            https://github.com/npm/hosted-git-info
VCS:            git:https://github.com/npm/hosted-git-info.git
#!RemoteAsset:  sha256:988a09eca3c9a02412a9043459f4f88a81a52289c61b5c08fbb80f623ffa549a
Source0:        https://registry.npmjs.org/hosted-git-info/-/hosted-git-info-9.0.3.tgz
Provides:       npm(hosted-git-info) = 9.0.3
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(lru-cache) = 11.6.6
Requires:       npm(lru-cache) = 11.6.6

%description
Provides metadata and conversions from repository urls for GitHub, Bitbucket and GitLab

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/hosted-git-info/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/hosted-git-info/package.json

%files
%{_prefix}/lib/node_modules/hosted-git-info

%changelog
%autochangelog
