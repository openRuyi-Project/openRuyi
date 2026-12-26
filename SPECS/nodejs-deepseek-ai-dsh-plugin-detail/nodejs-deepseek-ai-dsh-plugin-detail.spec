# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-plugin-detail
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Plugin detail documents: meta.detail or README selection, image paths, and local and npm CDN file sources
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:21b452a07ada5432c6c3afc91c295af7338b3427002052ccb3c8a1262cc9fc87
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-plugin-detail/-/dsh-plugin-detail-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-plugin-detail) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Plugin detail documents: meta.detail or README selection, image paths, and local and npm CDN file sources

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-plugin-detail/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-plugin-detail/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-plugin-detail

%changelog
%autochangelog
