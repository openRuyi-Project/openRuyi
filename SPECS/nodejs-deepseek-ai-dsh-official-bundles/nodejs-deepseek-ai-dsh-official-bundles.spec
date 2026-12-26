# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-official-bundles
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Installation-owned lists of official dsh bundles (shipped profile templates, optional, on-demand, connector, and retired bundles) and the plugin manager's protected and presented packages
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:cd390bfedd8c5c757e0529932abb78c3d50767c3544205a37e1e484c9034931d
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-official-bundles/-/dsh-official-bundles-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-official-bundles) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-package-manifest) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-package-manifest) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Installation-owned lists of official dsh bundles (shipped profile templates, optional, on-demand, connector, and retired bundles) and the plugin manager's protected and presented packages

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-official-bundles/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-official-bundles/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-official-bundles

%changelog
%autochangelog
