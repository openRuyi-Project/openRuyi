# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-client-ui-dockkit
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Docking layout kit: split-tree engine with invertible operations, and the React components that render and drive it (zero cordis)
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:a7f45f4fb547e0fc9564ba78e53edc47e46aa1a612bbb8839971a9a3dc86be69
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-client-ui-dockkit/-/dsh-client-ui-dockkit-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-client-ui-dockkit) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Docking layout kit: split-tree engine with invertible operations, and the React components that render and drive it (zero cordis)

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-dockkit/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-dockkit/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-ui-dockkit

%changelog
%autochangelog
